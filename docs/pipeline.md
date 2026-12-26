# Production pipeline

How an EXPLAINED FILMS Short goes from idea to published video.

## 1. Topic and hook

Every video starts with a question whose answer is surprising
("Smoking is banned on every plane — so why is there an ashtray in the
bathroom?"). The first 3 seconds are written first and must stop the
scroll on their own: a contradiction, a danger, or a visual that demands
an explanation.

## 2. Script

- English narration only, written for voice: short sentences, one idea
  per beat, no wasted words.
- Timed to scene windows (typically 2.5–5 seconds per scene) so the
  visuals and narration are planned together, not fitted afterwards.
- Structure: hook → setup → escalation ("but imagine…") → consequence →
  explanation → closing sting.

## 3. Frame-by-frame storyboard

Before any rendering, the whole video exists as a storyboard board: one
frame per shot showing

- character pose, body language, and hand gestures,
- camera angle and movement (push-in, pan, cutaway reveal),
- what the narration says during that exact shot.

The board is reviewed and approved first, so production never guesses.
Movement is motivated by the story — no random motion.

## 4. 3D production (code-based)

Scenes are built and animated in code with Three.js / WebGL:

- Semi-realistic 3D characters with a consistent recurring cast
  (main character: Safayet).
- Real articulated movement — walking, reaching, gripping, finger
  motion in close-ups — not narration over still images.
- Deterministic rendering: every frame is reproducible, so a single
  scene can be re-rendered and dropped into the edit without redoing
  the whole video.
- Preview renders of finished scenes are checked while the full video
  renders, so movement and camera problems are caught early.

## 5. Voiceover

English narration is produced per scene segment and fitted to its scene
window (trim, tempo, loudness), then mixed with sound design
(ambience, effects) and mastered to a consistent loudness target.

## 6. Captions with Whisper word timing

Caption timing is measured, not guessed:

1. The finished voiceover is transcribed with OpenAI Whisper
   (faster-whisper, word-level timestamps enabled).
2. Whisper's words are aligned back to the known script, so the
   on-screen text is exactly the script — punctuation and all.
3. Captions are chunked into 2–4 words, each chunk starting and ending
   on the exact spoken words.
4. The same transcript doubles as QC: it verifies the voiceover says
   exactly the script, in English, with no missing words.

Tool: [`../code/whisper_caption_timing.py`](../code/whisper_caption_timing.py)

## 7. Edit and QC

- Assembly with FFmpeg: scene concat, voice mix, ASS caption burn-in.
- Frame-by-frame QC pass: character continuity, hand/gesture quality,
  caption sync against the voice, audio levels, safe margins for the
  Shorts UI.
- Fixes are re-rendered per scene and re-checked before publishing.
