"""Regenerate the TLCD 1.0 cross-city example from the released event JSON files."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

CITIES = {"Nanjing": (3766, 14), "Changchun": (1407, 11)}
MODES = ("Autonomous Driving", "Manual Driving")
LOCAL_TIME = timezone(timedelta(hours=8))
FIELDS = ("event_id", "city", "date", "category", "driving_mode", "partition", "validation_fold")


def event_id(path, root):
    """Stable across platforms when the original Dataset/ hierarchy is preserved."""
    relative = path.relative_to(root).as_posix()
    return hashlib.sha256(relative.encode("utf-8")).hexdigest()


def read_event(path):
    root = path.parents[4]
    city_dir, category_dir, segment, _, _ = path.relative_to(root).parts
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    city = data["Location"].split(",")[-1].strip()
    day = data["Date"]
    mode = data["DrivingMode"]
    if city_dir != city + "_valid" or mode not in MODES:
        raise ValueError(f"Unexpected location or mode in {path}")
    start, end = map(int, data["Timestamp"].split("--"))
    if end <= start or any(datetime.fromtimestamp(t / 1000, LOCAL_TIME).date().isoformat()
                           != day for t in (start, end)):
        raise ValueError(f"Check Date and Timestamp in {path}")
    row = dict(event_id=event_id(path, root), city=city, date=day,
               category=category_dir.split("_", 1)[1], driving_mode=mode)
    return row, segment, start, end


def check_windows(windows):
    """Require disjoint time windows across assignments within each city."""
    for city, events in windows.items():
        latest_end = {}
        for start, end, group in sorted(events):
            if any(t > start for other, t in latest_end.items() if other != group):
                raise ValueError(f"Overlapping event windows across assignments in {city}")
            latest_end[group] = max(end, latest_end.get(group, 0))


def discover(segment):
    return [p for p in segment.glob("event_*/*_record.json") if not p.name.startswith(".")]


def build_split(root, workers):
    # Listing many event directories can be slow on a network drive.
    source_dirs = (s for city in CITIES for s in (root / (city + "_valid")).glob("[0-9][0-9]_*/*")
                   if not s.name.startswith("."))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        paths = sorted(p for chunk in pool.map(discover, source_dirs) for p in chunk)
        if len(paths) != sum(n for n, _ in CITIES.values()):
            raise ValueError(f"Expected 5173 TLCD 1.0 records under {root}, found {len(paths)}")
        events = list(pool.map(read_event, paths))
    rows = [event[0] for event in events]
    if len({r["event_id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate event IDs")
    days = {}
    for city, (count, n_days) in CITIES.items():
        dates = [r["date"] for r in rows if r["city"] == city]
        days[city] = sorted(set(dates))
        if len(dates) != count or len(days[city]) != n_days:
            raise ValueError(f"Check the event count and recording dates for {city}")
    folds = {day: i % 5 + 1 for i, day in enumerate(days["Nanjing"])}
    segments = {}
    windows = defaultdict(list)
    for row, segment, start, end in events:
        city = row["city"]
        row["partition"] = "development" if city == "Nanjing" else "test"
        row["validation_fold"] = folds[row["date"]] if city == "Nanjing" else ""
        group = (row["partition"], row["validation_fold"])
        if segments.setdefault((city, segment), group) != group:
            raise ValueError("One source segment occurs in multiple groups")
        windows[city].append((start, end, group))
    check_windows(windows)
    return sorted(rows, key=lambda r: (r["city"], r["date"], r["category"], r["event_id"]))


def report(rows):
    print("fold,split,events,autonomous,manual,categories,recording_days")
    for fold in range(1, 6):
        groups = defaultdict(list)
        for row in rows:
            if row["partition"] == "test":
                subset = "test"
            else:
                subset = "validation" if row["validation_fold"] == fold else "train"
            groups[subset].append(row)
        for subset in ("train", "validation", "test"):
            selected = groups[subset]
            modes = Counter(r["driving_mode"] for r in selected)
            print(fold, subset, len(selected), modes[MODES[0]], modes[MODES[1]],
                  len({r["category"] for r in selected}),
                  len({r["date"] for r in selected}), sep=",")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Dataset/ with both *_valid directories")
    parser.add_argument("--output", type=Path, default=Path("cross_city_split.csv"))
    parser.add_argument("--workers", type=int, default=4, help="Concurrent JSON readers")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    if args.output.exists():
        parser.error("Choose a new output path to avoid overwriting an existing file")
    rows = build_split(args.dataset.resolve(), args.workers)
    with args.output.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    report(rows)


if __name__ == "__main__":
    main()
