---
name: 2D Character Rig Animation — Claude, Muse AI, ChatGPT, Gemini & Antigravity
description: Build a 2D character rig as a performance system, not a single picture — split the character at natural joints, store every pivot numerically, give the pose library acting intent (listening, doubting, pointing, holding a prop), drive arcs with FK and contacts with IK, control the face per part (eye direction, lids, brows including asymmetry, mouth visemes with full closure on b/m/p), run a deterministic frame-addressed timeline with no unseeded random, and catch defects with a QA taxonomy (seam, pop, slide, collapse, flip, drift, occlusion, loop hitch) fixed in the rig, not patched shot by shot. Built for the lidi stickman (Diki), the dialog series, and the horror series (Agus, Mbah Kamil). Use when the user asks for a character rig, joint rigging, pose library, face controls, visemes, a deterministic timeline, or rig QA.
---

# 2D Character Rig Animation

A rig is a **performance system**, not a picture. One drawing of
Diki cannot listen, doubt, point, or pray — a rigged Diki can, and
does it the same way in every episode, because every joint, pivot,
and pose is written down numerically before the first frame is
rendered.

Proven ground: **Diki (lidi / dialog)** — a black-line stickman whose
only 6 expressions and fixed line weight must survive hundreds of
shots; **Agus and Mbah Kamil (horror "Pohon Pisang")** — full human
figures whose caping, parang, cane, and scar must stay on the correct
side of the body in every shot, in portrait and in landscape.

This skill covers **motion and rigging only**. It does not decide who
a character is — that is the Character Bible's job. The rig **reads
the bible**: the bible's Locked silhouette (height in heads, posture,
signature object) is the rig's input, and the rig never changes it.
If the bible says Agus is 7.5 heads with a scar on his
character-right cheek, the rig keeps him 7.5 heads with the scar on
that cheek in every pose. Identity lives in the bible; movement lives
here.

**No model lock-in.** The instructions are plain steps, plain tables,
and plain numbers. Any capable model (Claude, Muse, ChatGPT, Gemini)
can run them. The only script in this package is a small rig
validator (`scripts/rig_check.py`, Python standard library only).

> **Free edition (GitHub):** this repo contains the complete rig
> system (joint tree, pose library, FK/IK rules, face controls +
> viseme table, deterministic timeline, QA taxonomy, all 6
> templates, validator + 13 tests) and one worked rig (Diki,
> lidi/dialog, `references/RIG_DIKI.md` +
> `references/RIG_DIKI.json`). The worked horror rigs (Agus,
> Mbah Kamil) and the worked timeline
> (`references/TIMELINE_CONTOH.md` +
> `references/TIMELINE_DIKI.csv`) are in the complete edition on Agensi.io: https://www.agensi.io/skills/2d-character-rig-animation

## 0. The one rule — nothing floats

**Every contact is an IK constraint, and every IK constraint is
checked numerically in every frame.**

What this means in practice: a foot that should stand on the ground
stands on the ground (y = 0 in rig space, not "about" 0). A hand that
should hold a table, a prop, or a cane holds it — the hand pivot and
the prop pivot share the same coordinates in that frame. A character
sitting on a chair has their hip pivot on the chair seat and their
feet on the floor or on the chair rung, never in the air between.

The rule is the reason this skill exists. The most common rig
failure is not a bad pose — it is a contact that was left to the
artist's eye instead of to a number. When a foot floats 5 pixels
above the floor, the audience reads it instantly, even if they
cannot name it. When a hand misses a prop by a few pixels, the prop
reads as floating too.

- Before any render, list every contact in the shot (feet–ground,
  hand–prop, hip–chair, cane–ground). Each one becomes an IK target
  with coordinates (§3).
- If a contact cannot be given coordinates, the shot is not ready.
  Change the pose until it can.
- Never fix a floating contact by moving the camera. Move the rig.

## 1. The joint tree — split at natural joints, store pivots numerically

Split the character at **natural joints** — the places a real body
bends: neck, shoulders, elbows, wrists, hips, knees, ankles. Never
split mid-limb, and never split where the audience expects a solid
shape (never through the head, never through the chest).

Three rules, in order:

1. **Overlap beyond the visible edge.** Every limb segment is drawn
   longer than the distance between its two joints — 0.15 head-units
   of overlap at each end — so that a rotation never opens a gap.
   A gap between upper arm and forearm is a seam defect (§6), and
   it is prevented here, at build time, not found at QA time.
2. **Pivots are numbers, not pictures.** Every joint has a pivot
   stored as `[x, y]` in rig space (see the coordinate system
   below). A pivot that exists only in a drawing will drift the
   first time the rig is rebuilt. A pivot that is a number can be
   checked by the validator (§8).
3. **One root, one chain.** The root is the ground point between the
   feet (or the chair seat, when sitting). Every joint traces back
   to the root through its parents. A joint with no parent is an
   orphan — the validator rejects it.

### Coordinate system

Rig space uses **head-units**: 1 unit = 1 head height of the
character. Origin `(0, 0)` is the ground point between the feet,
y points up, x points to the character's right. All pivots are
`[x, y]` in these units, so the same rig spec works at any render
size: multiply by the rendered head height in pixels.

Worked example — Diki (lidi stickman), standing, arms at sides,
total height 5.5 units:

| Joint | Parent | Pivot [x, y] | Notes |
|---|---|---|---|
| `root` | — | `[0, 0]` | Ground, between the feet |
| `hip` | `root` | `[0, 2.5]` | Pelvis centre |
| `neck` | `hip` | `[0, 4.5]` | Base of the head |
| `head` | `neck` | `[0, 5.0]` | Head centre; radius 0.5 |
| `shoulder_L` | `neck` | `[-0.35, 4.4]` | Character-left shoulder |
| `elbow_L` | `shoulder_L` | `[-0.85, 3.6]` | |
| `wrist_L` | `elbow_L` | `[-1.05, 2.8]` | At rest, arms at sides |
| `shoulder_R` | `neck` | `[0.35, 4.4]` | Character-right shoulder |
| `elbow_R` | `shoulder_R` | `[0.85, 3.6]` | |
| `wrist_R` | `elbow_R` | `[1.05, 2.8]` | |
| `knee_L` | `hip` | `[-0.35, 1.25]` | |
| `ankle_L` | `knee_L` | `[-0.35, 0.1]` | Foot touches ground (IK) |
| `knee_R` | `hip` | `[0.35, 1.25]` | |
| `ankle_R` | `knee_R` | `[0.35, 0.1]` | Foot touches ground (IK) |

These numbers are measured from Diki's reference frames. For a new
character, measure again from that character's bible silhouette —
never copy Diki's numbers onto another body. Full worked rig in this free edition: Diki
(`references/RIG_DIKI.md`, machine-readable in
`references/RIG_DIKI.json`). The worked horror rigs
(`references/RIG_AGUS.md`, `references/RIG_MBAH_KAMIL.md`) are in
the complete edition on Agensi.io.

## 2. The pose library — acting intent, not emoji poses

A pose library entry is **an acting intent with joints attached**,
not a picture. "Happy" is not a pose. "Listening, leaning in,
hands still" is a pose — it tells the animator which joints move,
which stay, and why.

Every entry has: an intent (one verb phrase), the joints that move,
the joints that stay, the contact that must hold, and a hold
duration in frames. Write the intent first; the joints follow it.

| Pose | Intent | Joints that move | Contacts that must hold |
|---|---|---|---|
| `mendengarkan` | Listening, leaning in | `neck` +8°, `head` +5° forward | Both feet on ground (IK) |
| `ragu` | Doubting, weighing | `head` tilt 10° to one side, `shoulder_R` +15° (shrug) | Both feet on ground (IK) |
| `menunjuk` | Pointing at the topic | `shoulder_R`, `elbow_R`, `wrist_R` extend to target | `wrist_R` tip at the pointed object |
| `memegang_prop` | Holding the topic prop | `shoulder`, `elbow`, `wrist` of the holding arm | `wrist` shares coordinates with the prop grip |
| `duduk` | Sitting on a chair | `hip` to seat, `knee` 90°, `ankle` to floor/rung | Hip on seat, feet on floor or rung (IK) |
| `berjalan` | Walking, light and bouncy (Diki) | `hip` bob ±0.1, `knee`/`ankle` alternating | One foot on ground at all times (IK, alternating) |
| `terkejut` | Surprise — "ternyata!" | `head` back 8°, both arms raised | Both feet on ground (IK) |
| `khusyuk` | Prayer, head bowed | `head` bowed 20°, arms at sides | Both feet on ground (IK) |

Rules for the library:

- A pose without an intent is rejected. If you cannot name what
  the character is doing in one verb phrase, the pose is decoration.
- A pose that exists only to look nice is cut. Every pose must
  serve a narration beat.
- Poses are reused, not invented per shot. If a new shot needs a
  pose that is not in the library, add it to the library first —
  with its intent, joints, and contacts — then use it.
- The library is per character. Diki's `khusyuk` (head bowed,
  arms at sides) is not Agus's `khusyuk`; Agus holds his parang
  while he prays, so his arm chain is different.

## 3. FK for arcs, IK for contacts

Two kinds of motion, two kinds of control. Mixing them up is how
feet slide and hands miss props.

| Chain | Control | Why |
|---|---|---|
| Spine, head, hair | **FK** (forward kinematics) | Arcs. The head follows the spine; the hair follows the head. Each joint rotates from its parent, and the arc reads as natural motion. |
| Arms reaching, legs stepping | **FK** for the swing, **IK** for the landing | The arm swings freely (FK) until the hand must touch something — then the hand is IK-pinned to the target. |
| Feet on the ground, hands on a table/prop, hand on chest, cane on the ground | **IK** (inverse kinematics) | Contacts. The target position is fixed (ground y = 0, prop grip coordinates), and the joints solve to reach it. If the target moves, the whole chain follows. |
| Sitting (hip on chair, feet on floor) | **IK** for hip + feet | Both ends are pinned; the knees solve between them. |

The test for which control to use: **if it must touch something,
it is IK. If it arcs through the air, it is FK.** When in doubt,
make it IK — a pinned contact that looks stiff is easier to fix
than a floating contact that looks wrong.

Secondary chains — hair, clothes, sarong, caping brim — **follow
the main action with a controlled delay of 2–3 frames** (at 24 fps).
They never lead, and they never move on their own. A sarong that
swings before the leg moves is a pop defect (§6). Record the delay
in the rig spec; the validator checks that every secondary chain
declares one.

## 4. Face controls — one control per part, visemes on the beat

The face is **split into separate controls**. One control that
moves everything at once cannot act — it can only change pictures.

| Control | What it does | Range |
|---|---|---|
| Eye direction | Where the character looks | Left / centre / right / up / down, in degrees from centre |
| Eyelids | Open, half, closed | 0 (closed) to 100 (wide open); a blink is 2 frames down, 2 frames up |
| Brows | Each brow separately, **including asymmetry** | Each brow −10° to +10°; one brow up and one down is allowed and often the whole performance |
| Mouth shape | Viseme (see table) | One viseme per syllable, on the syllable's frame |

**Visemes follow speech timing.** One syllable, one viseme, on the
syllable's frame — never on the word's frame. The mouth is the
character's clock: if the visemes are early, the character looks
dubbed; if they are late, the character looks drunk.

Full closure on lip sounds: **b, m, p** close the lips completely
for at least 1 frame. A `b` without closure is the single most
visible lip-sync failure there is. Worked viseme table for
Indonesian (full table in `references/FACE_CONTROLS.md`):

| Sound | Mouth |
|---|---|
| a | Open wide |
| i | Lips spread, teeth near |
| u | Lips rounded, small opening |
| e | Mid open, relaxed |
| o | Rounded, medium opening |
| b / m / p | **Full closure, ≥1 frame** |
| f / v | Lower lip to upper teeth |
| s / z | Teeth near, lips slightly apart |
| t / d / n / l | Slightly open, tongue tip up |
| k / g / ng | Open, back of tongue raised |
| h | Open, relaxed |
| w | Rounded, like u |
| y | Spread, like i |
| r | Slightly open, tongue raised |

**A specific still pose often reads better than constant idle.**
Do not add idle motion to fill time. If the narration beat is
"he listens", the pose is `mendengarkan` held still — not a
looped sway. Idle motion is allowed only as a seeded, declared
loop (§5), and only when the beat is genuinely empty. A held,
specific still is acting; a generic sway is wallpaper.

Face controls are per character, and they obey the bible's Locked
traits. Diki has **no brows** (Locked: never eyebrows) and dot eyes
— his face controls are eye position (dots move), lid state (dots
open/closed/v), and mouth line (smile / flat / small "O") only.
Giving Diki brows would break his bible. Agus has brows, lids, and
a full mouth — and his scar stays on the character-right cheek in
every expression.

## 5. The deterministic timeline — frame-addressed state, no unseeded random

Hand the animation over as **state addressed by frame**: for every
frame, the pose, the face, and the contacts are written down. If a
frame's state cannot be derived from the timeline, the timeline is
incomplete.

Rules:

1. **Frames are integers, from 0, strictly increasing.** The first
   row is frame 0. The last row is the final frame of the shot.
2. **No random without a seed.** A blink, an idle sway, a hair
   flutter — if it varies, it carries a seed number, and the same
   seed reproduces the same frames. Unseeded random is rejected by
   the validator: it makes the render unrepeatable and the QA
   uncheckable.
3. **One pose per row, one face per row.** A row is `frame, pose,
   face, seed, note`. A pose that is not in the library is rejected.
4. **The timeline is checkable backwards.** Given any frame number,
   you can read the pose, the face, and the contacts without
   playing the video. That is what makes a 5x audit possible:
   the auditor reads the timeline, then watches the render, and
   the two must agree.

Worked example — Diki, lidi, 24 fps, 4 seconds (frames 0–95),
narration "Malam ini, kita belajar..." (the full worked timeline
`references/TIMELINE_CONTOH.md`, machine-readable in
`references/TIMELINE_DIKI.csv`, is in the complete edition on
Agensi.io; in this free edition, the same rows are the table
below, and the blank timeline to fill in is
`templates/TIMELINE_TEMPLATE.csv`):

| Frame | Pose | Face | Seed | Note |
|---|---|---|---|---|
| 0 | `senyum` | senyum | — | Greeting, chest open |
| 24 | `menunjuk` | senyum | — | Pointing at the topic board |
| 30 | `menunjuk` | blink | 7 | Seeded blink, 2 frames down |
| 48 | `tenang` | tenang | — | Calm walking, head bowed |
| 72 | `khusyuk` | khusyuk | — | Prayer beat, arms at sides |
| 78 | `khusyuk` | blink | 7 | Seeded blink, same seed |
| 95 | `khusyuk` | khusyuk | — | Final frame, hold |

## 6. QA defect taxonomy — fix it in the rig, not in the shot

Classify every defect by its rig cause, and fix the cause. Patching
one shot leaves the next shot broken the same way.

| Defect | What you see | Rig cause | Fix in the rig |
|---|---|---|---|
| `seam` / `gap` | A visible gap opens between two limb segments during rotation | Segment drawn too short; no overlap beyond the joint | Lengthen segments to overlap 0.15 head-units past each joint (§1) |
| `pop` | A joint or secondary chain jumps position between frames | Secondary chain leading the main action, or a keyframe with no in-between | Set secondary delay to 2–3 frames after the main action; add the missing in-between |
| `slide` | A contact point drifts — a foot slides on the ground, a hand slides on a prop | Contact left to FK instead of IK | Pin the contact with IK to fixed coordinates (§3) |
| `collapse` | A limb folds flat or a joint bends the wrong way | IK target out of reach, or a joint with no rotation limit | Move the IK target within reach; add a rotation limit to the joint |
| `flip` | An elbow or knee switches sides mid-motion | IK solver flipping between solutions | Lock the pole direction (elbow points back, knee points forward) in the rig spec |
| `drift` | The character slowly changes — height, proportions, or a trait creeps shot by shot | Pivots re-measured per shot instead of read from the spec | Read pivots from the rig spec only; never re-measure per shot |
| `occlusion` | A limb or prop disappears behind the body when it should be visible (or the reverse) | Draw order not declared per pose | Declare draw order per pose in the pose library |
| `loop_hitch` | A visible jump where a loop restarts | Loop start and end poses differ | Make the loop's first and last frames identical; check by playing the loop 3 times |

QA pass order: run the validator (`scripts/rig_check.py`) first —
it catches the structural causes (missing pivots, orphans, unseeded
random, unpinned IK). Then watch the render once per defect class,
not once per shot: one pass for seams, one for slides, one for
pops, and so on. A defect found in a shot is fixed in the rig spec
and re-rendered; the fix is verified on every shot that uses the
same joint, not only on the shot where it was found.

## 7. Vertical crop variants — reframe, don't mirror

Portrait 9:16 and landscape 16:9 are **different rigs of the same
character**, not crops of one render. When a shot moves between
formats:

1. **Reframe the root.** Move the root (and the camera) so the
   action stays in frame; do not scale the character down to fit.
2. **Change the gesture if an arm leaves the vertical frame.**
   If `menunjuk` points outside the 9:16 frame, pick a closer
   gesture (`menunjuk` with a bent elbow, or a head turn toward
   the topic) — do not shrink the character.
3. **Never mirror when a side forbids it.** Agus's scar is on his
   character-right cheek and his parang hangs at his character-right
   hip. Mirroring the render would move the scar to the wrong cheek
   and the parang to the wrong hip. Declare `no_mirror: true` in
   the rig spec for any character with a one-sided mark or prop;
   the validator rejects any timeline row that mirrors such a rig.
4. **Re-check every IK contact after reframing.** A foot that was
   on the ground in landscape must still be on the ground in
   portrait — the ground line moves, the contact does not float.

## 8. Build order — 7 steps, in order

1. **Bible first.** Read the character's bible (Character Bible
   skill). Copy the Locked silhouette, height in heads, posture,
   and signature object into the rig spec. No bible, no rig.
2. **Joint tree.** Split at natural joints (§1). Write the table
   with parents and numeric pivots.
3. **FK / IK assignment.** Mark every chain FK or IK (§3). List
   every contact with its target coordinates.
4. **Pose library.** Write the poses with acting intent (§2).
   Reuse, don't invent per shot.
5. **Face sheet.** Split the face into controls and write the
   viseme table for the character (§4).
6. **Timeline.** Write the frame-addressed timeline with seeds
   (§5). Run the validator: `python3 scripts/rig_check.py
   --rig references/RIG_DIKI.json --timeline
   templates/TIMELINE_TEMPLATE.csv` (in the complete edition, the
   worked timeline is `references/TIMELINE_DIKI.csv`).
7. **QA pass.** Run the defect taxonomy (§6) on the render, one
   pass per defect class. Fix in the rig, re-render, re-check
   every shot that uses the same joint.

## 9. What is in this package

- `SKILL.md` — this skill.
- `LICENSE.md` — MIT License, © 2026 Ade Nurcahya Dandika.
- `ATTRIBUTION.md` — source of the adapted pattern + the original
  MIT license text.
- `references/RIG_DIKI.md` — worked rig spec: Diki (lidi stickman).
- `references/RIG_DIKI.json` — the same rig as a machine-readable
  spec (validator input).
- `references/RIG_AGUS.md` — complete edition only — worked rig spec: Agus (horror) (Agensi.io).
- `references/RIG_MBAH_KAMIL.md` — complete edition only — worked rig spec: Mbah Kamil
  (horror, bent spine, cane) (Agensi.io).
- `references/FACE_CONTROLS.md` — face controls + full Indonesian
  viseme table + worked expressions.
- `references/QA_TAXONOMY.md` — defect taxonomy with worked
  examples from Ade's series.
- `references/TIMELINE_CONTOH.md` — complete edition only — worked deterministic timeline
  (Diki, 4 seconds, 24 fps) with notes (Agensi.io).
- `references/TIMELINE_DIKI.csv` — complete edition only — the same timeline as a
  machine-readable CSV (validator input) (Agensi.io).
- `templates/RIG_TEMPLATE.md` — blank rig spec.
- `templates/RIG_TEMPLATE.json` — blank rig spec (validator input).
- `templates/POSE_LIBRARY_TEMPLATE.md` — blank pose library.
- `templates/FACE_CONTROL_TEMPLATE.md` — blank face sheet.
- `templates/TIMELINE_TEMPLATE.csv` — blank timeline.
- `templates/QA_CHECKLIST.md` — QA checklist, one pass per defect
  class.
- `scripts/rig_check.py` — rig + timeline validator (Python
  standard library only, no dependencies).
- `scripts/tests/test_rig_check.py` — 13 unit tests for the
  validator.

## 10. Gotchas

- **A rig is not a drawing.** If the rig spec has no numbers, it
  is a drawing with extra steps. Every joint needs a numeric
  pivot, or the validator will reject it — and it should.
- **Copying another character's pivots is the Agus mistake in a
  new costume.** Diki's numbers belong to Diki. Measure every new
  character from their own bible silhouette.
- **FK arms + IK hands is the most common mix-up.** The arm swings
  (FK) and the hand lands (IK). If the hand is FK all the way, it
  will miss the prop by a few pixels — and the prop will look like
  it floats.
- **A blink without a seed is unrepeatable.** Two renders of the
  same shot will blink on different frames, and the QA auditor
  will see a defect that is not there — or miss one that is.
- **Mirroring is not a shortcut.** It moves scars, props, and
  signature objects to the wrong side. If the character has any
  one-sided trait, mirror is forbidden, not discouraged.
- **The pose library is not a wish list.** A pose with no intent
  and no contacts is decoration. Cut it before it reaches a shot.
- **This skill does not decide identity.** If a character looks
  like someone else, the fix is in the Character Bible (wrong
  reference), not in this rig. Do not "fix" identity by changing
  pivots.

## 11. License

MIT License, © 2026 Ade Nurcahya Dandika (see `LICENSE.md`).
The workflow pattern of this skill is adapted from
`2d-character-rig-animation` in generative-media-skills by
calesthio (MIT License) — see `ATTRIBUTION.md`. The original
project's text was not copied; every file in this package was
written anew.
