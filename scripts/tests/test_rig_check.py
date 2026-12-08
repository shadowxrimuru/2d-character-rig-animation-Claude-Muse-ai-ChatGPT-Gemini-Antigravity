#!/usr/bin/env python3
"""Unit tests for scripts/rig_check.py (2D Character Rig Animation).

Run from the skill folder:
    python3 -m unittest discover -s scripts/tests -v

The good-rig tests load the worked rig (references/RIG_DIKI.json)
with the blank timeline template (templates/TIMELINE_TEMPLATE.csv),
so they also prove the shipped files pass the validator. (In the
complete edition, the worked timeline references/TIMELINE_DIKI.csv
is used instead.)
"""

import copy
import csv
import io
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import rig_check

WORKDIR = os.path.join(os.path.dirname(__file__), "..", "..")


def load_good_rig():
    with open(os.path.join(WORKDIR, "references", "RIG_DIKI.json"), encoding="utf-8") as handle:
        return json.load(handle)


def load_good_rows():
    with open(os.path.join(WORKDIR, "templates", "TIMELINE_TEMPLATE.csv"), newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class TestGoodFiles(unittest.TestCase):
    def test_good_rig_passes(self):
        self.assertEqual(rig_check.check_rig(load_good_rig()), [])

    def test_good_timeline_passes(self):
        rig = load_good_rig()
        self.assertEqual(rig_check.check_timeline(rig, load_good_rows()), [])


class TestRigStructure(unittest.TestCase):
    def test_joint_missing_pivot(self):
        rig = load_good_rig()
        del rig["joints"][1]["pivot"]
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("hip" in e and "pivot" in e for e in errors), errors)

    def test_joint_pivot_not_numeric(self):
        rig = load_good_rig()
        rig["joints"][1]["pivot"] = ["a", 2.5]
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("hip" in e and "pivot" in e for e in errors), errors)

    def test_orphan_joint_and_double_root(self):
        rig = load_good_rig()
        rig["joints"][1]["parent"] = "no_such_joint"
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("orphan" in e for e in errors), errors)

        rig = load_good_rig()
        rig["joints"][1]["parent"] = None
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("exactly one root" in e for e in errors), errors)

    def test_ik_joint_without_contact(self):
        rig = load_good_rig()
        rig["ik_contacts"] = [c for c in rig["ik_contacts"] if c["joint"] != "ankle_L"]
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("ankle_L" in e for e in errors), errors)

    def test_face_controls_missing_mouth(self):
        rig = load_good_rig()
        rig["face_controls"] = ["eye_direction", "lids"]
        errors = rig_check.check_rig(rig)
        self.assertTrue(any("mouth" in e for e in errors), errors)


class TestTimeline(unittest.TestCase):
    def test_frames_not_increasing(self):
        rig = load_good_rig()
        rows = load_good_rows()
        rows[1]["frame"] = "10"  # 10 after 0, before 30 -> 30 after 10 is fine; break it:
        rows[2]["frame"] = "5"
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("strictly increasing" in e for e in errors), errors)

    def test_first_frame_not_zero(self):
        rig = load_good_rig()
        rows = load_good_rows()
        rows[0]["frame"] = "1"
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("first frame must be 0" in e for e in errors), errors)

    def test_pose_not_in_library(self):
        rig = load_good_rig()
        rows = load_good_rows()
        rows[1]["pose"] = "terbang"  # not a pose; also breaks the nothing-floats rule
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("terbang" in e for e in errors), errors)

    def test_blink_without_seed(self):
        rig = load_good_rig()
        rows = load_good_rows()
        rows[2]["seed"] = ""
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("seed" in e for e in errors), errors)

    def test_mirror_forbidden_for_no_mirror_rig(self):
        rig = load_good_rig()
        rig["no_mirror"] = True
        rows = load_good_rows()
        rows[1]["note"] = "mirror the shot for the close-up"
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("mirror" in e for e in errors), errors)

    def test_last_frame_not_duration_minus_one(self):
        rig = load_good_rig()
        rows = load_good_rows()
        rows[-1]["frame"] = "90"
        errors = rig_check.check_timeline(rig, rows)
        self.assertTrue(any("duration-1" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
