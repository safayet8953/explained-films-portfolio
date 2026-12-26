#!/usr/bin/env python3
"""Whisper word-level caption timing for EXPLAINED FILMS production.

Usage:
  whisper_caption_timing.py <audio> <script_captions.json> <out_dir>

- Transcribes audio with faster-whisper (small.en, int8, CPU),
  word_timestamps=True, language=en.
- Aligns Whisper words to the known script words (from the existing
  captions.json chunks, so on-screen text stays exactly the script).
- Writes into <out_dir>:
    whisper_words.json          [{word, start, end, probability}]
    captions_whisper.json       drop-in [{start, end, text}] chunks
                                (same 2-4 word chunks as captions.json,
                                 timings from Whisper word alignment)
    captions_whisper.srt        SRT of the chunks
    whisper_timing_report.json  transcript vs script verification
"""
import difflib
import json
import re
import sys
from pathlib import Path

from faster_whisper import WhisperModel

MODEL_DIR = Path.home() / "workspace/tools/whisper-models"


def norm(tok: str) -> str:
    tok = tok.lower().replace("—", " ").replace("-", " ")
    tok = re.sub(r"[^a-z0-9' ]", "", tok)
    return tok.strip()


def expand(tokens):
    """Expand hyphenated/dashed script tokens into matchable pieces,
    remembering which original token each piece belongs to."""
    pieces, owner = [], []
    for i, t in enumerate(tokens):
        parts = [p for p in re.split(r"[—\-]", t) if norm(p)]
        if not parts:
            parts = [t]
        for p in parts:
            pieces.append(norm(p))
            owner.append(i)
    return pieces, owner


def main():
    audio, captions_path, out_dir = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)
    chunks = json.loads(captions_path.read_text())
    script_text = " ".join(c["text"] for c in chunks)
    script_tokens = script_text.split()

    model = WhisperModel(
        "small.en", device="cpu", compute_type="int8",
        cpu_threads=2, download_root=str(MODEL_DIR),
    )
    # decode with ffmpeg to 16k mono float32 (avoids PyAV version issues)
    import subprocess

    import numpy as np

    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", audio, "-ar", "16000", "-ac", "1",
         "-f", "f32le", "-"],
        capture_output=True, check=True).stdout
    audio_arr = np.frombuffer(raw, dtype=np.float32)
    segments, info = model.transcribe(
        audio_arr, language="en", word_timestamps=True, beam_size=5,
        vad_filter=False, condition_on_previous_text=False,
    )
    words = []
    for seg in segments:
        for w in seg.words or []:
            words.append({
                "word": w.word.strip(),
                "start": round(w.start, 3),
                "end": round(w.end, 3),
                "probability": round(w.probability, 3),
            })
    transcript = " ".join(w["word"] for w in words)

    # --- align script tokens to whisper words -------------------------------
    s_pieces, s_owner = expand(script_tokens)
    w_pieces, w_owner = expand([w["word"] for w in words])
    sm = difflib.SequenceMatcher(a=s_pieces, b=w_pieces, autojunk=False)
    # script piece -> whisper word index
    piece_to_word = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace"):
            for k in range(min(i2 - i1, j2 - j1)):
                piece_to_word[i1 + k] = w_owner[j1 + k]
    # script token -> (start, end) from its matched pieces
    token_time = {}
    for piece_idx, word_idx in piece_to_word.items():
        tok = s_owner[piece_idx]
        w = words[word_idx]
        if tok in token_time:
            token_time[tok][0] = min(token_time[tok][0], w["start"])
            token_time[tok][1] = max(token_time[tok][1], w["end"])
        else:
            token_time[tok] = [w["start"], w["end"]]
    # interpolate any unmatched script tokens between neighbours
    n = len(script_tokens)
    for i in range(n):
        if i not in token_time:
            prev_end = token_time[i - 1][1] if i > 0 and (i - 1) in token_time else 0.0
            nxt = next((token_time[j][0] for j in range(i + 1, n) if j in token_time), prev_end + 0.3)
            token_time[i] = [prev_end, max(nxt, prev_end + 0.05)]

    # --- rebuild chunks with whisper timings --------------------------------
    out_chunks, idx = [], 0
    for c in chunks:
        k = len(c["text"].split())
        start = token_time[idx][0]
        end = token_time[idx + k - 1][1]
        out_chunks.append({"start": round(start, 3), "end": round(end, 3), "text": c["text"]})
        idx += k
    # no overlaps / monotonic
    for i in range(1, len(out_chunks)):
        if out_chunks[i]["start"] < out_chunks[i - 1]["end"]:
            out_chunks[i]["start"] = out_chunks[i - 1]["end"]
        if out_chunks[i]["end"] <= out_chunks[i]["start"]:
            out_chunks[i]["end"] = round(out_chunks[i]["start"] + 0.05, 3)

    def srt_time(t):
        ms = int(round(t * 1000))
        h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    (out_dir / "whisper_words.json").write_text(json.dumps(words, indent=2) + "\n")
    (out_dir / "captions_whisper.json").write_text(
        json.dumps(out_chunks, indent=2, ensure_ascii=False) + "\n")
    (out_dir / "captions_whisper.srt").write_text("\n".join(
        f"{i+1}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}\n"
        for i, c in enumerate(out_chunks)))

    ratio = difflib.SequenceMatcher(
        a=norm(script_text).split(), b=norm(transcript).split()).ratio()
    report = {
        "audio": audio,
        "model": "faster-whisper small.en int8 cpu word_timestamps",
        "detected_language": info.language,
        "language_probability": round(info.language_probability, 3),
        "audio_duration_s": round(info.duration, 3),
        "whisper_word_count": len(words),
        "script_word_count": n,
        "script_tokens_matched": len([i for i in range(n)
                                      if any(s_owner[p] == i for p in piece_to_word)]),
        "transcript": transcript,
        "script": script_text,
        "normalized_similarity": round(ratio, 4),
        "chunks": len(out_chunks),
        "first_caption": out_chunks[0],
        "last_caption": out_chunks[-1],
    }
    (out_dir / "whisper_timing_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
