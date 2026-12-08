# 2D Character Rig Animation — Claude, Muse AI, ChatGPT, Gemini & Antigravity

Build a 2D character rig as a performance system, not a single picture — split the character at natural joints with overlap beyond visible edges so rotation never opens gaps, store every pivot numerically in head-units, give the pose library acting intent (listening, doubting, pointing, holding a prop), drive arcs with FK and contacts with IK (feet on the ground, hand on a prop), split the face into separate controls (eye direction, eyelids, brows including asymmetry, mouth visemes with full closure on b/m/p), and hand the animation over as a deterministic frame-addressed timeline with no unseeded random, checked by an 8-defect QA taxonomy fixed in the rig, not patched shot by shot.

- **Rule zero:** nothing floats — every contact is an IK constraint, checked numerically in every frame (foot on the ground y = 0, hand sharing coordinates with the prop grip, hip on the chair seat).
- **One rig, any render size:** pivots are `[x, y]` in head-units (1 unit = 1 head height), origin at the ground between the feet, so the same spec works at any render size.
- **Proven on:** the lidi stickman Diki (5.5 head-units, 12 poses) — his numbers are measured from his reference frames.
- **Honest note:** this skill covers motion and rigging only. It does not decide who a character is — that is the Character Bible's job. The rig reads the bible's Locked silhouette and never changes it.

## Free edition (this repo)

This is the free edition (v1). It contains the complete system: `SKILL.md` (the 11-section workflow), the worked rig `references/RIG_DIKI.md` with its machine-readable spec `references/RIG_DIKI.json`, face controls + the full 17-row Indonesian viseme table (`references/FACE_CONTROLS.md`), the defect taxonomy with worked examples (`references/QA_TAXONOMY.md`), all 6 templates (`RIG_TEMPLATE.md` + `RIG_TEMPLATE.json`, `POSE_LIBRARY_TEMPLATE.md`, `FACE_CONTROL_TEMPLATE.md`, `TIMELINE_TEMPLATE.csv`, `QA_CHECKLIST.md`), and the validator `scripts/rig_check.py` (Python stdlib only, 14 checks) with its 13 unit tests.

The worked horror rigs (`references/RIG_AGUS.md`, `references/RIG_MBAH_KAMIL.md`) and the worked timeline (`references/TIMELINE_CONTOH.md`, `references/TIMELINE_DIKI.csv`) are **not** in this repo — they are in the complete edition.

## Complete edition ($6 on Agensi.io)

The complete edition adds the worked horror rigs and the worked timeline: https://www.agensi.io/skills/2d-character-rig-animation

## Structure

```
├── SKILL.md                 # Workflow + operating rules (read this first)
├── README.md                # This file
├── LICENSE.md               # MIT License
├── ATTRIBUTION.md           # Credit to the adapted source (calesthio, MIT)
├── .gitignore               # Ignores Python bytecode caches
├── references/
│   ├── RIG_DIKI.md          # Worked rig spec — Diki, lidi/dialog stickman
│   ├── RIG_DIKI.json        # The same rig as a machine-readable spec (validator input)
│   ├── FACE_CONTROLS.md     # Face controls + full Indonesian viseme table
│   └── QA_TAXONOMY.md       # Defect taxonomy with worked examples
├── templates/
│   ├── RIG_TEMPLATE.md      # Blank rig spec
│   ├── RIG_TEMPLATE.json    # Blank rig spec (validator input)
│   ├── POSE_LIBRARY_TEMPLATE.md  # Blank pose library
│   ├── FACE_CONTROL_TEMPLATE.md  # Blank face sheet
│   ├── TIMELINE_TEMPLATE.csv     # Blank timeline
│   └── QA_CHECKLIST.md      # QA checklist, one pass per defect class
└── scripts/
    ├── rig_check.py         # Rig + timeline validator (Python stdlib only)
    └── tests/
        └── test_rig_check.py  # 13 tests for the validator
```

## How to use

1. Install this folder as a skill in Claude, Muse AI, ChatGPT, Gemini, or Antigravity.
2. Ask for a character rig: give it one character and their bible, and the skill guides it from the joint tree and numeric pivots to the pose library, face sheet, and deterministic timeline.
3. Run the validator on every rig + timeline before calling the shot done: `python3 scripts/rig_check.py --rig references/RIG_DIKI.json --timeline templates/TIMELINE_TEMPLATE.csv` — zero errors, then the QA pass, one pass per defect class.

## Origin & credit

Original work, written from scratch by Ade Nurcahya Dandika (© 2026, MIT). The workflow pattern is adapted from **generative-media-skills** (skill `2d-character-rig-animation`) by **calesthio** (https://github.com/calesthio/generative-media-skills, MIT License, Copyright (c) 2026 generative-media-skills contributors) — the original text was NOT copied; the pattern (rig as a performance system, numeric pivots with overlap, pose library with acting intent, FK for arcs and IK for contacts, face split into controls with visemes, deterministic frame-addressed timeline, defect taxonomy fixed in the rig, reframe-don't-mirror) was adapted. The original MIT license text is reproduced in `ATTRIBUTION.md`.

## License

MIT License — Copyright (c) 2026 Ade Nurcahya Dandika. See `LICENSE.md`.

## More Skills from the Same Creator

- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 animated shorts with cute 3D stickman characters, a stylized 3D cartoon world, and professional camera moves. https://github.com/shadowxrimuru/Melek-ilmu-stickman-shorts-claude
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 stick-figure Shorts: a thin-line blue figure under a full moon, a minimalist house, and big bilingual text (Indonesian + English). https://github.com/shadowxrimuru/Oyen-stick-figure-shorts-Claude-Muse-ai-cgpt-Gemini-
- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/stickman-world-unstoppable-shorts
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/oyen-stick-figure-shorts-claude-muse-ai-chatgpt-gemini
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — make a vertical 9:16 animated short film from a raw idea to a finished MP4: character sheets, story bible, keyframes, shot plans, Indonesian TTS narration, ffmpeg assembly. https://github.com/shadowxrimuru/Animated-short-film-studio-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — turn a YouTube video into meaningful chapter clips: semantic chapter map, frame-accurate cuts, batch English → Indonesian subtitles, bilingual SRT, burned subtitles. https://github.com/shadowxrimuru/YouTube-chapter-clipper-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/animated-short-film-studio-claude-muse-ai-chatgpt-gemini-antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/youtube-chapter-clipper-claude-muse-ai-chatgpt-gemini-antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 9:16: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction. https://github.com/shadowxrimuru/Horror-village-video-ai-portrait-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 16:9: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction, for long-form YouTube. https://github.com/shadowxrimuru/Horror-village-video-ai-landscape-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-portrait
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-landscape
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — a ~60 s vertical animated story short in the "2D characters in a colourful 3D world" style, rendered with three.js inside Remotion: Indonesian village world, stickman characters, measured look values, look-match loop. https://github.com/shadowxrimuru/Animated-story-shorts-3d-world-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/animated-story-shorts-3d-world
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — kinetic typography reels for Reels and Shorts: Indonesian syllable karaoke, three original WebGL layers, shape-continuity transitions, music from the same timeline, rendered with three.js inside Remotion. https://github.com/shadowxrimuru/Kinetic-typography-reels-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/kinetic-typography-reels
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — keep a recurring character recognizably the same across every shot of a series: layered bible with Locked / Flexible / Story-changing tolerances, per-shot continuity ledger with a Python validator, 5-paragraph prompt bundle, reference pack guide. https://github.com/shadowxrimuru/Character-bible-continuity-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($2) — the complete edition on Agensi.io, with the worked horror bibles (Agus, Mbah Kamil, Siti starter) and the worked 12-row ledger from the "Pohon Pisang" series not in the free version. https://www.agensi.io/skills/character-bible-continuity
- **2D Character Rig Animation — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — rig a 2D character as a performance system: numeric pivots in head-units, pose library with acting intent, FK arcs + IK contacts, per-part face controls with a 17-row Indonesian viseme table, deterministic frame-addressed timeline, 8-defect QA taxonomy, Python validator. https://github.com/shadowxrimuru/2d-character-rig-animation-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **2D Character Rig Animation — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the worked horror rigs (Agus, Mbah Kamil) and the worked timeline (TIMELINE_CONTOH.md + TIMELINE_DIKI.csv) not in the free version. https://www.agensi.io/skills/2d-character-rig-animation
