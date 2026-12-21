#!/usr/bin/env python3
"""Check TLCD playback and CSV time axes, or recompute totals from timing groups."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from statistics import median

from validate_dataset_integrity import VIDEO_TOKENS, discover_event_dirs, validate_event

KEY = ("record_duration_ms", "csv_rows", "frames_per_video")
VIEWS = len(VIDEO_TOKENS)


def count_frames(path):
    """Check the actual MP4 presentation times before using the 30 Hz grid."""
    import av

    with av.open(str(path)) as container:
        if len(container.streams.video) != 1:
            raise ValueError(f"{path}: expected one video stream")
        stream = container.streams.video[0]
        if stream.codec_context.name != "h264" or stream.average_rate != 30:
            raise ValueError(f"{path}: expected H.264 at 30 Hz")
        # Demuxing can yield B-frames in decode order. Ignore empty flush packets.
        times = [packet.pts for packet in container.demux(stream) if packet.size]
        if not times or None in times or len(times) != stream.frames:
            raise ValueError(f"{path}: incomplete presentation timestamps")
        times.sort()
        delta = stream.time_base * 30
        if any((t - times[0]) * delta != k for k, t in enumerate(times)):
            raise ValueError(f"{path}: irregular presentation times")
        return len(times)


def scan(root):
    groups = Counter()
    for event in discover_event_dirs(root):
        audit = validate_event(event, root, "skip")
        if audit["issues"]:
            raise ValueError(f"{event}: {audit['issues']}")
        counts = {count_frames(p) for p in (event / "video").glob("*.mp4")}
        if len(counts) != 1:
            raise ValueError(f"{event}: views have different frame counts")
        duration_ms = round(audit["record_duration_s"] * 1000)
        groups[duration_ms, audit["csv_rows"], counts.pop()] += 1
    return groups


def aggregate(groups):
    """A group combines events with identical zero-based, equally spaced axes."""
    if not groups:
        raise ValueError("no events found")
    rows, errors = [], []
    for (ms, n, m), count in sorted(groups.items()):
        if min(ms, n, m, count) < 1:
            raise ValueError("durations, counts and group sizes must be positive")
        # 30*T and the observed count can differ by at most half a frame.
        error = abs(1000 * m - 30 * ms)
        if error > 500:
            raise ValueError(f"{m} frames for {ms} ms exceeds the half-frame limit")
        errors.extend([error] * count)
        # k/30 <= (n-1)/100. Every third video frame falls exactly on a CSV row.
        covered = min(m, 3 * (n - 1) // 10 + 1)
        exact = (covered + 2) // 3
        videos = VIEWS * count
        rows.append(dict(record_duration_ms=ms, csv_rows=n, frames_per_video=m,
                         events=count, videos=videos, frames=m * videos,
                         covered=covered * videos, exact=exact * videos,
                         outside=(m - covered) * videos))
    result = {k: sum(row[k] for row in rows)
              for k in ("events", "videos", "frames", "covered", "exact", "outside")}
    result.update(
        coverage_percent=round(100 * result["covered"] / result["frames"], 8),
        max_nearest_csv_difference_ms=round(10 / 3, 9) if result["covered"] > result["exact"] else 0,
        median_absolute_duration_difference_ms=round(median(errors) / 30, 9),
        max_absolute_duration_difference_ms=round(max(errors) / 30, 9),
    )
    return rows, result


def from_table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        data = list(csv.DictReader(f))
    groups = {tuple(int(row[k]) for k in KEY): int(row["events"]) for row in data}
    rows, summary = aggregate(groups)
    if rows != [{k: int(v) for k, v in row.items()} for row in data]:
        raise ValueError("grouped values do not match counts recomputed from the time axes")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument("--dataset-root", type=Path, help="Scan the extracted event files")
    sources.add_argument("--groups", type=Path, help="Recompute totals using the published table")
    parser.add_argument("--output", type=Path, help="Save a new grouped CSV when scanning files")
    args = parser.parse_args()
    if args.groups:
        if args.output:
            parser.error("--output requires --dataset-root")
        summary = from_table(args.groups)
    else:
        if args.output and args.output.exists():
            parser.error("choose a new path for --output")
        rows, summary = aggregate(scan(args.dataset_root))
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
