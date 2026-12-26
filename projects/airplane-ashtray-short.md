# Sample project — "Why is there an ashtray in an airplane bathroom?"

A 30-second vertical (9:16, 1080×1920) 3D animated explainer Short,
produced end to end with the pipeline in [`../docs/pipeline.md`](../docs/pipeline.md).

## The hook (first 3 seconds)

> "Smoking is banned on every plane. So why is there an ashtray in the bathroom?"

A contradiction the viewer has probably never noticed — and now needs
explained.

## Story beats

| Time | Beat |
| --- | --- |
| 0–6s | Hook: smoking is banned — so why the ashtray? |
| 6–10s | "But imagine that ashtray was gone, and Jimmy lit a cigarette in secret." |
| 10–15s | He tosses it in the trash, right on top of paper towels |
| 15–20s | One tiny ember could start a fire and turn the whole flight into a disaster |
| 20–25s | The explanation: in the US, every airplane bathroom must have an ashtray — built for rule-breakers like Jimmy |
| 25–28s | Closing sting: getting caught could cost him thousands of dollars |

## How it was made

- **Storyboard first:** the full video was planned as a frame-by-frame
  storyboard board (one frame per shot — pose, gestures, camera)
  and approved before production.
- **3D animation in code:** semi-realistic 3D characters (main
  character Safayet, see `../assets/main_character_safayet.png`)
  animated with real body and hand movement in Three.js — walking,
  lighting a cigarette, tossing it in the trash, reacting to the fire.
- **Voiceover:** English narration produced in scene segments, fitted
  to each scene window, mixed with sound design (lighter flick, trash
  flap, fire crackle) and loudness-mastered.
- **Captions:** 2–4 word chunks synced to the narration with Whisper
  word-level timing (see [`../code/whisper_caption_timing.py`](../code/whisper_caption_timing.py)).
- **QC:** frame-by-frame review of movement, continuity, and caption
  sync; problem scenes re-rendered individually.

## What this demonstrates

- Hook-first short-form scripting
- Storyboard-driven 3D character animation with consistent cast
- Code-based, reproducible rendering pipeline (Three.js + FFmpeg)
- Measured caption sync (Whisper) instead of estimated timing
- Full production ownership: script → storyboard → animation → voice →
  captions → edit → QC
