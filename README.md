# EXPLAINED FILMS — 3D Animated Explainer & Story Shorts

I produce short-form **3D animated explainer and story videos** (YouTube Shorts format, 9:16) with a code-based production pipeline. Every video is built frame by frame: script, storyboard, 3D character animation with real body and hand movement, motivated camera work, English voiceover, and word-synced captions.

This repository is my portfolio and reference project — it documents what I make, how I make it, and includes a sample project and production code.

## What I do

- **3D animated story Shorts** — semi-realistic 3D characters acting out a story beat by beat, in the style of the top-performing animated story channels
- **3D explainer Shorts** — "how it works / why is this a thing" topics explained visually with cutaway-style 3D scenes
- **Hook-first scripting** — the first 3 seconds are designed to stop the scroll; every second after that earns the next one
- **Frame-by-frame storyboarding** — one storyboard frame per shot (character pose, hand gestures, camera move) approved before production starts
- **Character consistency** — a recurring main character, **Safayet**, kept identical across videos, with a fixed supporting cast
- **English voiceover + synced captions** — narration recorded/generated in English, captions timed to the voice word by word using OpenAI Whisper word-level alignment (see [`code/whisper_caption_timing.py`](code/whisper_caption_timing.py))

## Sample project

### Why is there an ashtray in an airplane bathroom? (30s Short)

A complete 30-second vertical 3D animated Short: smoking is banned on every plane — so why does every airplane bathroom still have an ashtray? The story follows what happens if a rule-breaker lights a cigarette in secret and tosses the ember into the trash.

- Case study: [`projects/airplane-ashtray-short.md`](projects/airplane-ashtray-short.md)
- Storyboard: frame-by-frame scenario board, one frame per shot (available on request)
- Main character reference: `assets/main_character_safayet.png`

## Production pipeline

1. **Topic & hook** — pick a question with a surprising answer; write the first-3-seconds hook first
2. **Script** — tight English narration, one idea per beat, written for a 30–60 second runtime
3. **Storyboard** — frame-by-frame scenario board: every shot's pose, gesture, and camera move planned before rendering
4. **3D production** — scenes built and animated in code (Three.js / WebGL), real character movement and hand gestures, no still-image slideshows
5. **Voiceover** — English narration timed to the scene windows
6. **Captions** — Whisper word-level timestamps aligned to the script, chunked into 2–4 word captions that land exactly on the spoken words
7. **Edit & QC** — assembly, sound design, frame-by-frame quality check (movement, caption sync, continuity) before publishing

Full details: [`docs/pipeline.md`](docs/pipeline.md)

## Tools & skills

| Area | Tools |
| --- | --- |
| 3D animation | Three.js / WebGL, code-driven character rigs and camera work |
| Video assembly | FFmpeg (concat, caption burn-in with ASS subtitles, loudness mastering) |
| Voice & captions | English TTS voiceover, OpenAI Whisper (faster-whisper) word alignment |
| Scripting / automation | Python, JavaScript / Node.js |
| Formats | 9:16 vertical Shorts (1080×1920), 16:9 explainers |

## Repository layout

```
README.md                              this portfolio page
docs/pipeline.md                       production pipeline in detail
projects/airplane-ashtray-short.md     sample project case study
code/whisper_caption_timing.py         caption timing tool (Whisper word alignment)
assets/                                character reference image
```

## Contact

GitHub: [@safayet8953](https://github.com/safayet8953)

Open to collaboration on animated explainer / story Shorts production.
