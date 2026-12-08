#!/usr/bin/env python3
"""Rig + timeline validator for the 2D Character Rig Animation skill.

Checks a rig spec (JSON) and a frame-addressed timeline (CSV) for
the structural rules of the skill:

  rig:  every joint has a numeric pivot; exactly one root; every
        other joint's parent exists (no orphans, no cycles); every
        IK joint has a contact target; face controls are declared
        (must include a mouth control and an eye/lid control);
        poses are declared; secondary chains declare a 2-3 frame
        delay; duration and fps are positive integers.
  timeline: header is exactly frame,pose,face,seed,note; frames are
        integers, strictly increasing, starting at 0; the last frame
        is duration-1; every pose is in the rig's pose library;
        blink / idle / random rows carry a seed; no mirror rows
        for a no_mirror rig.

Usage:
    python3 scripts/rig_check.py --rig references/RIG_DIKI.json \
        --timeline templates/TIMELINE_TEMPLATE.csv
    (in the complete edition, the worked timeline is
    references/TIMELINE_DIKI.csv)

Exit code 0 when everything passes, 1 otherwise. Python standard
library only, no dependencies.
"""

import argparse
import csv
import json
import sys

EXPECTED_HEADER = ["frame", "pose", "face", "seed", "note"]


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_rig(rig):
    """Return a list of error strings for the rig spec (empty = pass)."""
    errors = []

    if not isinstance(rig, dict):
        return ["rig: top level must be a JSON object"]

    joints = rig.get("joints")
    if not isinstance(joints, list) or not joints:
        errors.append("rig: 'joints' must be a non-empty list")
        return errors

    ids = set()
    for joint in joints:
        if not isinstance(joint, dict):
            errors.append("rig: every joint must be an object")
            continue
        jid = joint.get("id")
        if not isinstance(jid, str) or not jid:
            errors.append("rig: every joint needs a string 'id'")
            continue
        ids.add(jid)
        pivot = joint.get("pivot")
        if (
            not isinstance(pivot, list)
            or len(pivot) != 2
            or not all(_is_number(v) for v in pivot)
        ):
            errors.append("rig: joint '%s' needs a numeric pivot [x, y]" % jid)
        if "parent" not in joint:
            errors.append("rig: joint '%s' needs a 'parent' field" % jid)

    roots = [j for j in joints if isinstance(j, dict) and j.get("parent") is None]
    if len(roots) != 1:
        errors.append("rig: exactly one root joint (parent null) is required, found %d" % len(roots))

    # Parent existence + cycle check: walk every joint up to the root.
    parents = {}
    for joint in joints:
        if isinstance(joint, dict) and isinstance(joint.get("id"), str):
            parents[joint["id"]] = joint.get("parent")
    for jid, parent in parents.items():
        if parent is None:
            continue
        if parent not in ids:
            errors.append("rig: joint '%s' has unknown parent '%s' (orphan)" % (jid, parent))
            continue
        seen = {jid}
        current = parent
        while current is not None:
            if current in seen:
                errors.append("rig: cycle in the joint chain at '%s'" % current)
                break
            seen.add(current)
            current = parents.get(current)

    contacts = rig.get("ik_contacts")
    contact_joints = set()
    if isinstance(contacts, list):
        for entry in contacts:
            if isinstance(entry, dict) and isinstance(entry.get("joint"), str):
                if not entry.get("target"):
                    errors.append("rig: IK contact for '%s' needs a non-empty target" % entry["joint"])
                contact_joints.add(entry["joint"])
    for joint in joints:
        if isinstance(joint, dict) and joint.get("control") == "ik":
            if joint.get("id") not in contact_joints:
                errors.append(
                    "rig: IK joint '%s' has no entry in 'ik_contacts'" % joint.get("id")
                )

    face = rig.get("face_controls")
    if not isinstance(face, list) or not face:
        errors.append("rig: 'face_controls' must be a non-empty list")
    else:
        if "mouth" not in face:
            errors.append("rig: face controls must include 'mouth'")
        if not any(c in face for c in ("eye_direction", "lids")):
            errors.append("rig: face controls must include 'eye_direction' or 'lids'")

    poses = rig.get("poses")
    if not isinstance(poses, list) or not poses or not all(isinstance(p, str) for p in poses):
        errors.append("rig: 'poses' must be a non-empty list of pose names")

    chains = rig.get("secondary_chains")
    if isinstance(chains, list):
        for chain in chains:
            if not isinstance(chain, dict):
                errors.append("rig: every secondary chain must be an object")
                continue
            delay = chain.get("delay")
            if not isinstance(delay, int) or delay < 2 or delay > 3:
                errors.append(
                    "rig: secondary chain '%s' needs a delay of 2-3 frames, got %r"
                    % (chain.get("name", "?"), delay)
                )

    duration = rig.get("duration_frames")
    if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
        errors.append("rig: 'duration_frames' must be a positive integer")
    fps = rig.get("fps")
    if not isinstance(fps, int) or isinstance(fps, bool) or fps <= 0:
        errors.append("rig: 'fps' must be a positive integer")

    return errors


def check_timeline(rig, rows):
    """Return a list of error strings for the timeline rows."""
    errors = []
    poses = set(rig.get("poses") or [])
    duration = rig.get("duration_frames")
    no_mirror = bool(rig.get("no_mirror"))

    if not rows:
        return ["timeline: no data rows"]

    frames = []
    for index, row in enumerate(rows):
        line = index + 2  # +1 for the header, +1 for 1-based lines
        frame = row.get("frame", "")
        try:
            frame_no = int(frame)
            if str(frame_no) != str(frame).strip():
                raise ValueError
        except (ValueError, TypeError):
            errors.append("timeline line %d: frame '%s' is not an integer" % (line, frame))
            continue
        frames.append(frame_no)

        pose = row.get("pose", "")
        if pose not in poses:
            errors.append(
                "timeline line %d: pose '%s' is not in the rig's pose library" % (line, pose)
            )

        face = row.get("face", "")
        seed = (row.get("seed") or "").strip()
        note = row.get("note", "") or ""
        needs_seed = face == "blink" or "random" in note.lower() or "idle" in note.lower()
        if needs_seed and not seed:
            errors.append(
                "timeline line %d: blink/idle/random row needs a seed (unseeded random is rejected)"
                % line
            )

        if no_mirror and "mirror" in note.lower():
            errors.append(
                "timeline line %d: mirror is forbidden for this rig (no_mirror)" % line
            )

    if frames:
        if frames[0] != 0:
            errors.append("timeline: first frame must be 0, got %d" % frames[0])
        for prev, cur in zip(frames, frames[1:]):
            if cur <= prev:
                errors.append(
                    "timeline: frames must be strictly increasing, got %d after %d" % (cur, prev)
                )
                break
        if isinstance(duration, int) and frames[-1] != duration - 1:
            errors.append(
                "timeline: last frame must be duration-1 (%d), got %d"
                % (duration - 1, frames[-1])
            )

    return errors


def load_timeline(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_HEADER:
            return None, [
                "timeline: header must be exactly %s, got %s"
                % (",".join(EXPECTED_HEADER), ",".join(reader.fieldnames or []))
            ]
        return list(reader), []


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a 2D character rig + timeline.")
    parser.add_argument("--rig", required=True, help="rig spec JSON file")
    parser.add_argument("--timeline", required=True, help="timeline CSV file")
    args = parser.parse_args(argv)

    errors = []
    try:
        with open(args.rig, encoding="utf-8") as handle:
            rig = json.load(handle)
    except (OSError, ValueError) as exc:
        print("rig: cannot load '%s': %s" % (args.rig, exc))
        return 1
    errors.extend(check_rig(rig))

    rows, header_errors = load_timeline(args.timeline)
    errors.extend(header_errors)
    if rows is not None:
        errors.extend(check_timeline(rig, rows))

    if errors:
        print("FAIL: %d error(s) in %s + %s" % (len(errors), args.rig, args.timeline))
        for error in errors:
            print("  - %s" % error)
        return 1

    print("OK: %s + %s" % (args.rig, args.timeline))
    return 0


if __name__ == "__main__":
    sys.exit(main())
