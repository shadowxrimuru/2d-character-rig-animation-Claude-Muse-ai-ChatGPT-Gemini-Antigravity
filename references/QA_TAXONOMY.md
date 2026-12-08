# QA defect taxonomy — worked examples

Classify every defect by its rig cause, and fix the cause. Patching
one shot leaves the next shot broken the same way. QA pass order:
run the validator first (it catches the structural causes), then
watch the render once per defect class — one pass for seams, one
for slides, one for pops, and so on.

## seam / gap

- **What you see:** a visible gap opens between two limb segments
  during rotation — the arm looks detached at the elbow for a few
  frames.
- **Rig cause:** segment drawn too short; no overlap beyond the
  joint.
- **Fix in the rig:** lengthen segments to overlap 0.15 head-units
  past each joint (SKILL.md §1). Re-render every shot that uses
  the joint.
- **Worked example:** Diki's `menunjuk` — in the first lidi tests,
  the forearm separated from the upper arm at full extension. The
  fix was not in the shot: the forearm segment was lengthened
  0.15 units past the elbow in `RIG_DIKI.md`, and the defect never
  appeared again in any pointing shot.

## pop

- **What you see:** a joint or a secondary chain jumps position
  between two frames — the caping brim teleports, or an elbow snaps.
- **Rig cause:** a secondary chain leading the main action, or a
  keyframe with no in-between.
- **Fix in the rig:** set the secondary delay to 2–3 frames after
  the main action; add the missing in-between frame.
- **Worked example:** Agus's caping brim in `menebang` — the brim
  moved on the same frame as the head instead of 2 frames later,
  so it looked glued to the swing. Delaying the brim by 2 frames
  fixed it.

## slide

- **What you see:** a contact point drifts — a foot slides on the
  ground, a hand slides along a prop, the cane tip skates.
- **Rig cause:** the contact was left to FK instead of IK.
- **Fix in the rig:** pin the contact with IK to fixed coordinates
  (SKILL.md §3). A foot on the ground is y = 0 in every frame it
  touches; a cane tip is pinned to its ground point.
- **Worked example:** Mbah Kamil's walk in `berjalan_tongkat` —
  the cane tip slid forward while the body moved to it. The fix:
  the cane tip is IK-pinned to the ground through the whole
  sequence (plant → weight shift → step), and it never moves while
  planted.

## collapse

- **What you see:** a limb folds flat, or a joint bends the wrong
  way — a knee bends backwards, an elbow folds into the chest.
- **Rig cause:** IK target out of reach, or a joint with no
  rotation limit.
- **Fix in the rig:** move the IK target within reach of the chain;
  add a rotation limit to the joint (knee: 0° to 140° forward
  only; elbow: 0° to 150° backward only).
- **Worked example:** Diki's `duduk` — the knee bent past 90° and
  the shin folded under the chair. The fix: a 140° forward limit
  on the knee joint in the rig spec.

## flip

- **What you see:** an elbow or knee switches sides mid-motion —
  the elbow points forward in one frame and backward in the next.
- **Rig cause:** the IK solver flipping between two solutions.
- **Fix in the rig:** lock the pole direction in the rig spec
  (elbow points back, knee points forward). Never leave the pole
  direction to the solver.
- **Worked example:** Agus's parang arm in `menebang` — at the top
  of the swing the elbow flipped forward for 2 frames. Locking
  the elbow pole to "back" in `RIG_AGUS.md` (complete edition) removed it.

## drift

- **What you see:** the character slowly changes across shots —
  height creeps, proportions shift, a trait changes without a
  story reason.
- **Rig cause:** pivots re-measured per shot instead of read from
  the spec.
- **Fix in the rig:** read pivots from the rig spec only; never
  re-measure per shot. If the bible changes, the rig spec changes
  once, in one place, and every shot re-renders from it.
- **Worked example:** the Agus case — Agus looked like Diki
  because he was built from Diki's asset and template instead of
  from his own bible. That is identity drift, and the Character
  Bible skill catches it; the rig's job is to never re-measure
  Agus from Diki's numbers again.

## occlusion

- **What you see:** a limb or prop disappears behind the body when
  it should be visible — or pops in front when it should be hidden.
- **Rig cause:** draw order not declared per pose.
- **Fix in the rig:** declare draw order per pose in the pose
  library (e.g. in `menunjuk`, the pointing arm draws in front of
  the chest; in `memegang_prop`, the prop draws in front of the
  hand).
- **Worked example:** Diki's `memegang_prop` with a book — the book
  drew behind the hand in the first test, so the hand looked empty.
  Declaring "prop in front of hand" in the pose entry fixed it.

## loop_hitch

- **What you see:** a visible jump where a loop restarts — the
  walk cycle hiccups every 24 frames.
- **Rig cause:** the loop's start and end poses differ.
- **Fix in the rig:** make the loop's first and last frames
  identical. Check by playing the loop 3 times in a row; a hitch
  you can feel on the third play is a hitch the audience will feel
  on the first.
- **Worked example:** Diki's `berjalan` — the hip bob was +0.1 at
  frame 0 and −0.1 at the last frame, so every loop restart jumped.
  Setting both to +0.1 (same value, same pose) removed it.
