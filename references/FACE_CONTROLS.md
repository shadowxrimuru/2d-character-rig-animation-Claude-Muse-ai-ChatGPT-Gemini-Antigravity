# Face controls + Indonesian viseme table

The face is split into separate controls (§4 of the skill). This
file is the reference for what each control does, the full viseme
table for Indonesian, and how the three worked characters map their
expressions onto the controls.

## The four controls

| Control | What it does | Range | Notes |
|---|---|---|---|
| Eye direction | Where the character looks | Left / centre / right / up / down, in degrees from centre | The eyes lead every head turn by 2–3 frames: eyes move first, head follows. Eyes that move with the head (same frame) read as a mask. |
| Eyelids | Open, half, closed | 0 (closed) to 100 (wide open) | A blink is 2 frames down, 2 frames up (3 + 3 for Mbah Kamil). A blink is never random — it is seeded (§5 of the skill). |
| Brows | Each brow separately, including asymmetry | Each brow −10° to +10° | One brow up and one down is allowed and often the whole performance: doubt, suspicion, "are you sure?" |
| Mouth shape | Viseme (table below) | One viseme per syllable, on the syllable's frame | Full closure on b / m / p for at least 1 frame — no exceptions. |

## Full viseme table (Indonesian)

One syllable, one viseme, on the syllable's frame. Worked example:
"malam" = ma-lam → viseme `m` (full closure) on the `ma` frame,
viseme `a` on the `lam` frame. "Pohon pisang" = po-hon pi-sang →
`o`, `o` (with `n`), `i`, `a` (with `ng`).

| Sound | Mouth shape | Notes |
|---|---|---|
| a | Open wide | Jaw down, tongue low |
| i | Lips spread, teeth near | Corners pulled back |
| u | Lips rounded, small opening | Lips pushed forward |
| e | Mid open, relaxed | Neutral, jaw half |
| o | Rounded, medium opening | Lips rounded, jaw half |
| b / m / p | **Full closure, ≥1 frame** | Lips together. The most visible failure if skipped. |
| f / v | Lower lip to upper teeth | Light contact, not a bite |
| s / z | Teeth near, lips slightly apart | Small gap, no rounding |
| t / d / n / l | Slightly open, tongue tip up | Tongue behind upper teeth |
| k / g / ng | Open, back of tongue raised | Jaw open, tongue back |
| h | Open, relaxed | Like a soft `a` |
| w | Rounded, like u | Short, glides into the next vowel |
| y | Spread, like i | Short, glides into the next vowel |
| r | Slightly open, tongue raised | Tip up, no trill visible |
| c / j / sy | Lips slightly rounded, teeth near | Between `s` and `y` |
| ny | Spread, tongue to palate | Like `i` + `y` |
| kh | Open, back of tongue raised | Like `k`, breathier |

## Worked expressions

### Diki (lidi) — dot eyes + line mouth only, no brows

Diki's face controls are only eye position, lid state, and mouth
line — the bible forbids brows. His 6 expressions map like this:

| Expression | Eyes | Mouth | Body cue |
|---|---|---|---|
| `senyum` | black dots | small black smile | chest slightly open |
| `tenang` | closed (v) black | flat black line | shoulders relaxed, head slightly bowed |
| `khusyuk` | closed (v) black | flat black line | head slightly bowed, arms at sides |
| `rindu` | black dots, inner ends up | small flat black line | head slightly bowed, hand to chest |
| `syukur` | closed (v) black | wide black smile | head slightly bowed, chest open |
| `terkejut` | wide (big) black | small full black "O" | body slightly back, arms raised |

Note: Diki's mouth line still follows the viseme table while he
speaks — but only within his 3 allowed shapes (smile / flat /
"O"). The line never becomes lips. When Diki says "malam", the `m`
is a flat line (closure = the line flattens and shortens for 1
frame), and the `a` is a small open "O".

### Agus (horror) — full face

| Expression | Eyes | Brows | Mouth |
|---|---|---|---|
| worried | Wide, fixed on the grove | Both raised, inner ends up | Slightly open |
| determined | Narrowed, fixed on target | Lowered, straight | Closed, tight |
| afraid | Wide, looking back | One raised higher (asymmetry) | Open |

### Mbah Kamil (horror) — full face, older

Same controls as Agus, but: blinks are slower (3 frames down,
3 up), brow range is smaller (±8°), and the mouth opens less.
Age reads in the speed of the face, not in extra lines.

## Secondary face rules

- **The eyes lead.** Eyes move 2–3 frames before the head turns.
  Head and eyes moving on the same frame reads as a mask.
- **A specific still beats idle.** A held `mendengarkan` (listening)
  with eyes fixed on the speaker is acting. A looped sway with
  wandering eyes is wallpaper.
- **Never animate a Locked trait.** Diki never gets brows. Agus's
  scar never moves. A face control that changes a Locked trait is
  not a control — it is drift, and the Character Bible skill
  catches it.
