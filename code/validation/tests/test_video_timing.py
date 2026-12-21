import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/validation"))

import audit_video_timing as timing
import validate_dataset_integrity as inventory
import validate_video_integrity as video


class VideoTimingTests(unittest.TestCase):
    def test_published_counts(self):
        result = timing.from_table(ROOT / "statistics/technical_validation/video_metadata_file_audit.csv")
        self.assertEqual(result["events"], 5173)
        self.assertEqual(result["videos"], 36211)
        self.assertEqual(result["frames"], 9133117)
        self.assertEqual(result["covered"], 9131381)
        self.assertEqual(result["exact"], 3050481)
        self.assertEqual(result["outside"], 1736)
        self.assertAlmostEqual(result["max_nearest_csv_difference_ms"], 10 / 3)
        self.assertAlmostEqual(result["max_absolute_duration_difference_ms"], 1000 / 60)
        self.assertEqual(result["median_absolute_duration_difference_ms"], 0)

    def test_both_half_frame_ties(self):
        for n in (253, 254):
            _, summary = timing.aggregate({(8450, 846, n): 1})
            self.assertEqual(summary["frames"], n * 7)
        for n in (252, 255):
            with self.assertRaises(ValueError):
                timing.aggregate({(8450, 846, n): 1})

    def test_closed_csv_interval(self):
        for n in (90, 91, 92):
            _, result = timing.aggregate({(1000, n, 30): 1})
            covered = sum(10 * k <= 3 * (n - 1) for k in range(30))
            self.assertEqual(result["covered"], covered * 7)
            self.assertEqual(result["outside"], (30 - covered) * 7)

    def test_record_duration_and_skipped_inventory(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            event = root / "Changchun_valid/category/segment/event_30"
            (event / "video").mkdir(parents=True)
            for tag in inventory.VIDEO_TOKENS:
                (event / "video" / f"video_{tag}_event_030.mp4").write_bytes(b"video")
            record = {"Timestamp": "1700000000000 -- 1700000001000"}
            path = event / "event_record.json"
            path.write_text(json.dumps(record))
            for suffix in inventory.CSV_SUFFIXES:
                (event / f"event_{suffix}").write_text(
                    "event_time\n" + "".join(f"{k / 100:.2f}\n" for k in range(1, 93))
                )
            skip = inventory.validate_event(event, root, "skip")
            self.assertIsNone(skip["video_duration_within_half_frame"])
            self.assertAlmostEqual(skip["structured_duration_s"], 0.91)
            self.assertAlmostEqual(skip["record_duration_s"], 1)
            for duration, passed in ((1, True), (1 + 1 / 60, True), (1.02, False)):
                response = (dict(duration_s=duration, frame_rate_fps=30), "")
                with patch.object(inventory, "probe_video", return_value=response):
                    row = inventory.validate_event(event, root, "probe")
                    self.assertEqual(row["video_duration_within_half_frame"], passed)
                with patch.object(video, "probe_video", return_value=response):
                    audit = video.audit_video(path, "event", 1, "probe")
                    self.assertEqual(audit["within_half_frame"], passed)
            path.write_text("{}")
            with self.assertRaises(ValueError):
                inventory.record_duration_ms(event)


if __name__ == "__main__":
    unittest.main()
