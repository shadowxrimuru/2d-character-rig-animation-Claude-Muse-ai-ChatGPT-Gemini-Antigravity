# QA checklist — one pass per defect class

Run the validator first (`python3 scripts/rig_check.py --rig
<rig.json> --timeline <timeline.csv>`). Then watch the render once
per defect class below — not once per shot. A defect found in a
shot is fixed **in the rig spec** and re-rendered; the fix is
verified on every shot that uses the same joint, not only on the
shot where it was found.

## Validator (structural)

- [ ] Validator exits 0 (no errors).
- [ ] Every joint has a numeric pivot.
- [ ] No orphan joints (every joint traces back to the root).
- [ ] Every IK joint has a contact target.
- [ ] No unseeded random (every blink/idle carries a seed).
- [ ] Timeline frames start at 0, strictly increasing, last frame
  is duration − 1.
- [ ] Every timeline pose is in the pose library.
- [ ] No mirror rows for a `no_mirror` rig.

## seam / gap

- [ ] No gap opens between limb segments during any rotation.
- [ ] Fix (if found): lengthen segments to 0.15 head-units overlap
  past each joint — in the rig spec, not in the shot.

## pop

- [ ] No joint or secondary chain jumps position between frames.
- [ ] Secondary chains (hair, clothes, sarong, caping) move 2–3
  frames after the main action, never before.
- [ ] Fix (if found): set the secondary delay; add the missing
  in-between frame.

## slide

- [ ] No foot slides on the ground; no hand slides on a prop; no
  cane tip skates.
- [ ] Every contact is IK-pinned to fixed coordinates in every
  frame it touches.
- [ ] Fix (if found): pin the contact with IK — in the rig spec.

## collapse

- [ ] No limb folds flat; no joint bends the wrong way.
- [ ] IK targets are within reach of their chains.
- [ ] Joints have rotation limits (knee forward only, elbow back
  only).
- [ ] Fix (if found): move the IK target within reach; add the
  rotation limit.

## flip

- [ ] No elbow or knee switches sides mid-motion.
- [ ] Pole directions are locked in the rig spec (elbow back,
  knee forward).
- [ ] Fix (if found): lock the pole direction.

## drift

- [ ] The character's height, proportions, and Locked traits are
  the same in every shot.
- [ ] Pivots were read from the rig spec, never re-measured per
  shot.
- [ ] Fix (if found): correct the rig spec once, re-render every
  shot that uses it.

## occlusion

- [ ] No limb or prop disappears behind the body when it should be
  visible (and no pop-in-front when it should be hidden).
- [ ] Draw order is declared per pose where it matters.
- [ ] Fix (if found): declare the draw order in the pose entry.

## loop_hitch

- [ ] Every loop's first and last frames are identical.
- [ ] Played 3 times in a row: no visible jump at the restart.
- [ ] Fix (if found): make the first and last frames identical.

## Vertical crop (if the shot ships in 9:16 and 16:9)

- [ ] Root reframed per format; character not scaled down to fit.
- [ ] Gestures changed where an arm would leave the vertical
  frame.
- [ ] No mirror on a `no_mirror` rig (scar / one-sided prop stays
  on the correct side).
- [ ] Every IK contact re-checked after reframing.
