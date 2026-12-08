# Rig template — [CHARACTER NAME]

Source of truth for identity: the Character Bible entry for this
character. Copy the Locked silhouette, height in heads, posture,
and signature object below. **No bible, no rig.**

## Coordinate system

Rig space in head-units: 1 unit = 1 head height. Origin `(0, 0)` is
the ground point between the feet, y up, x to the character's
right. Total height: [___] units.

## Joint tree

Fill every row. Every joint needs a numeric pivot `[x, y]` and a
parent that exists. The root has no parent. Overlap: every limb
segment is drawn 0.15 units past each joint.

| Joint | Parent | Pivot [x, y] | Control (FK / IK / fixed) | Notes |
|---|---|---|---|---|
| `root` | — | `[0, 0]` | fixed | Ground, between the feet |
| `hip` | `root` | | | |
| `neck` | `hip` | | | |
| `head` | `neck` | | | Head centre; radius [___] |
| `shoulder_L` | `neck` | | | |
| `elbow_L` | `shoulder_L` | | | |
| `wrist_L` | `elbow_L` | | | |
| `shoulder_R` | `neck` | | | |
| `elbow_R` | `shoulder_R` | | | Pole: elbow points back |
| `wrist_R` | `elbow_R` | | | |
| `knee_L` | `hip` | | | Pole: knee points forward |
| `ankle_L` | `knee_L` | | | Foot on ground (IK) |
| `knee_R` | `hip` | | | Pole: knee points forward |
| `ankle_R` | `knee_R` | | | Foot on ground (IK) |

Add rows for signature objects (parang, cane, caping) as children
of the joint that holds them.

## IK contacts

| Joint | Target | When |
|---|---|---|
| `ankle_L`, `ankle_R` | Ground, y = 0 | Always, except mid-step |
| | | |
| | | |

Every IK joint must have a row here, or the validator rejects the
rig.

## Secondary chains

| Chain | Follows | Delay (frames) |
|---|---|---|
| | | 2–3 |

Every secondary chain (hair, clothes, sarong, caping brim) follows
the main action with a delay of 2–3 frames. It never leads.

## No-mirror

`no_mirror: [true / false]` — true if the character has any
one-sided mark or prop (scar, signature object on one side).
Reason: [___]
