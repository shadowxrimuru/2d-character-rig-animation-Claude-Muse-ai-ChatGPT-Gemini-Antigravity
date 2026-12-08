# Worked rig — Diki (lidi / dialog series)

Source of truth for identity: the Character Bible entry for Diki
(black-line stickman, circle head, two black dot eyes, small black
line mouth, thin black stick limbs, no hair, no hat, no clothes;
only 6 expressions). This rig adds **motion** to that identity and
never changes it.

## Coordinate system

Rig space in head-units: 1 unit = 1 head height. Origin `(0, 0)` is
the ground point between the feet, y up, x to the character's
right. Total height 5.5 units.

## Joint tree

| Joint | Parent | Pivot [x, y] | Control | Notes |
|---|---|---|---|---|
| `root` | — | `[0, 0]` | fixed | Ground, between the feet |
| `hip` | `root` | `[0, 2.5]` | FK | Pelvis centre |
| `neck` | `hip` | `[0, 4.5]` | FK | Base of the head |
| `head` | `neck` | `[0, 5.0]` | FK | Head centre; radius 0.5 |
| `shoulder_L` | `neck` | `[-0.35, 4.4]` | FK | Character-left |
| `elbow_L` | `shoulder_L` | `[-0.85, 3.6]` | FK | |
| `wrist_L` | `elbow_L` | `[-1.05, 2.8]` | IK on contact | At rest, arm at side |
| `shoulder_R` | `neck` | `[0.35, 4.4]` | FK | Character-right |
| `elbow_R` | `shoulder_R` | `[0.85, 3.6]` | FK | |
| `wrist_R` | `elbow_R` | `[1.05, 2.8]` | IK on contact | At rest, arm at side |
| `knee_L` | `hip` | `[-0.35, 1.25]` | FK | Pole: knee points forward |
| `ankle_L` | `knee_L` | `[-0.35, 0.1]` | IK | Foot on ground, y = 0 |
| `knee_R` | `hip` | `[0.35, 1.25]` | FK | Pole: knee points forward |
| `ankle_R` | `knee_R` | `[0.35, 0.1]` | IK | Foot on ground, y = 0 |

Overlap: every limb segment is drawn 0.15 units past each joint,
so no rotation opens a seam.

## IK contacts

| Joint | Target | When |
|---|---|---|
| `ankle_L`, `ankle_R` | Ground, y = 0 | Always, except mid-step (one foot at a time) |
| `wrist_L` / `wrist_R` | Prop grip coordinates | Only in `memegang_prop` |
| `wrist_R` | Pointed object coordinates | Only in `menunjuk` |
| `hip` | Chair seat `[0, 1.4]` | Only in `duduk` (with feet on floor/rung) |

## Secondary chains

None — Diki has no hair, no clothes, no hat. There is nothing
secondary to delay. (This is a feature of the character, not a gap
in the rig.)

## Pose library (Diki)

| Pose | Intent | Moving joints | Hold |
|---|---|---|---|
| `senyum` | Greeting, chest open | `neck` 0°, `head` 0°, arms at sides | 12–24 frames |
| `tenang` | Calm walking, reflecting | `head` bowed 10°, shoulders relaxed | 24–48 frames |
| `khusyuk` | Prayer, head bowed | `head` bowed 20°, arms at sides | 24–48 frames |
| `rindu` | Longing, hand to chest | `head` bowed 10°, `wrist_R` to chest (IK) | 24 frames |
| `syukur` | Gratitude, relief after sujud | `head` bowed 10°, chest open | 24 frames |
| `terkejut` | Surprise — "ternyata!" | `head` back 8°, both arms raised | 12 frames |
| `mendengarkan` | Listening, leaning in | `neck` +8°, `head` +5° forward | 24–48 frames |
| `ragu` | Doubting, weighing | `head` tilt 10°, `shoulder_R` +15° (shrug) | 24 frames |
| `menunjuk` | Pointing at the topic | `shoulder_R`, `elbow_R`, `wrist_R` extend | 24–48 frames |
| `memegang_prop` | Holding the topic prop | Holding arm chain | 24–48 frames |
| `duduk` | Sitting on a chair | `hip` to seat, `knee` 90° | Whole shot |
| `berjalan` | Walking, light and bouncy | `hip` bob ±0.1, knees/ankles alternating | Loop, seeded |

## Face controls (Diki)

Locked by the bible: **no brows, ever**. Dot eyes and a line
mouth only.

| Control | Values |
|---|---|
| Eye position | Dots move: left / centre / right / up / down |
| Lids | Open (dots) / closed (v) / wide (big dots) |
| Mouth | Smile / flat line / small "O" |
| Visemes | Mouth line follows the viseme table, but only within the 3 allowed shapes (smile/flat/"O") — the line never becomes lips |

Expression → controls (from the bible's 6 allowed expressions):

| Expression | Eyes | Mouth | Body |
|---|---|---|---|
| `senyum` | black dots | small black smile | chest slightly open |
| `tenang` | closed (v) black | flat black line | shoulders relaxed, head slightly bowed |
| `khusyuk` | closed (v) black | flat black line | head slightly bowed, arms at sides |
| `rindu` | black dots, inner ends up | small flat black line | head slightly bowed, hand to chest |
| `syukur` | closed (v) black | wide black smile | head slightly bowed, chest open |
| `terkejut` | wide (big) black | small full black "O" | body slightly back, arms raised |

## No-mirror

`no_mirror: false` — Diki is symmetric (no scar, no one-sided
prop), so mirroring is allowed. The topic prop is held in either
hand as the shot needs.

## Machine-readable spec

`RIG_DIKI.json` in this folder is the same rig in JSON form — the
validator's input. If this file and that file ever disagree, the
JSON is wrong: fix it, don't edit this file to match.
