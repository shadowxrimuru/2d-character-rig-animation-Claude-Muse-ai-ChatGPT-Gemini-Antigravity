# Pose library template — [CHARACTER NAME]

A pose library entry is an **acting intent with joints attached**,
not a picture. "Happy" is not a pose. "Listening, leaning in,
hands still" is a pose. Fill every column; a pose without an intent
is rejected, and a pose without a contact that must hold is not
ready.

| Pose | Intent (one verb phrase) | Joints that move | Contacts that must hold | Hold (frames) |
|---|---|---|---|---|
| `mendengarkan` | Listening, leaning in | `neck` +8°, `head` +5° forward | Both feet on ground (IK) | 24–48 |
| `ragu` | Doubting, weighing | `head` tilt 10°, `shoulder_R` +15° (shrug) | Both feet on ground (IK) | 24 |
| `menunjuk` | Pointing at the topic | `shoulder_R`, `elbow_R`, `wrist_R` extend | `wrist_R` tip at the pointed object | 24–48 |
| `memegang_prop` | Holding the topic prop | Holding arm chain | `wrist` shares coordinates with the prop grip | 24–48 |
| `duduk` | Sitting on a chair | `hip` to seat, `knee` 90° | Hip on seat, feet on floor or rung (IK) | Whole shot |
| | | | | |
| | | | | |
| | | | | |

Rules:

- Poses are reused, not invented per shot. If a new shot needs a
  pose that is not here, add it here first — with intent, joints,
  and contacts — then use it.
- The library is per character. Another character's pose is a
  forbidden reference: copy the pattern (intent → joints →
  contacts), never the numbers.
- Declare draw order per pose when it matters (e.g. in
  `menunjuk`, the pointing arm draws in front of the chest; in
  `memegang_prop`, the prop draws in front of the hand).
