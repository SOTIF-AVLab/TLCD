#!/usr/bin/env python3
"""Check TLCD event counts from initial recording through review to release.

Use the checked-in source row counts by default. With --others-root, rescan
the original processing files to regenerate that input before validation.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import NamedTuple


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INVENTORY = REPOSITORY_ROOT / "statistics" / "01_city_category.csv"
DEFAULT_OUTPUT_DIR = REPOSITORY_ROOT / "statistics" / "technical_validation"
DEFAULT_SOURCE_COUNTS = DEFAULT_OUTPUT_DIR / "source_row_counts.csv"


class CityReview(NamedTuple):
    reviewed: int
    retained: int
    excluded: int
    repaired: int


# TLCD 1.0, Technical Validation, "Manual review and event curation".
# These are reported city totals. There is no per-candidate ledger here.
MANUSCRIPT_COUNTS = {
    "Changchun": CityReview(reviewed=1991, retained=1407, excluded=584, repaired=100),
    "Nanjing": CityReview(reviewed=5987, retained=3766, excluded=2221, repaired=203),
}

# Reference values for TLCD 1.0. Validate the source and release inventories
# against these counts instead of writing the reference values to the CSV.
EXPECTED_INITIAL = {"Changchun": 3491, "Nanjing": 8487}
EXPECTED_TOTALS = {
    "initially_recorded_events": 11978,
    "removed_before_processing": 4000,
    "reviewed_events": 7978,
    "excluded_after_review": 2805,
    "released_events": 5173,
    "repaired_events": 303,
}

CATEGORY_ORDER = [
    "MaxSpdlim",
    "MinSpdlim",
    "FollowDis",
    "LateralDis",
    "LaneChange",
    "ContinueLaneChange",
    "RoadMarking",
    "Overtake",
]

SELECTED_EVENT_SOURCES = {
    "Changchun": {
        "MaxSpdlim": ["zEvent_MaxSpdlim", "zEvent_MaxSpdlim_sign_1"],
        "MinSpdlim": ["zEvent_MinSpdlim", "zEvent_MinSpdlim_invalid"],
        "FollowDis": ["zEvent_FollowDis"],
        "LateralDis": ["zEvent_LateralDis"],
        "LaneChange": ["zEvent_LaneChange"],
        "ContinueLaneChange": ["zEvent_ContinueLaneChange"],
        "RoadMarking": ["zEvent_RoadMarking"],
        "Overtake": ["zEvent_Overtake"],
    },
    "Nanjing": {
        "MaxSpdlim": [
            "zEvent_MaxSpdlim",
            "zEvent_MaxSpdlim_sign_1",
            "zEvent_MaxSpdlim_sign_2",
        ],
        "MinSpdlim": [
            "zEvent_MinSpdlim_sign_1_to_0",
            "zEvent_MinSpdlim_expressway_lane_min_speed",
            "zEvent_MinSpdlim_invalid",
        ],
        "FollowDis": ["zEvent_FollowDis"],
        "LateralDis": ["zEvent_LateralDis"],
        "LaneChange": ["zEvent_LaneChange"],
        "ContinueLaneChange": ["zEvent_ContinueLaneChange"],
        "RoadMarking": ["zEvent_RoadMarking"],
        "Overtake": ["zEvent_Overtake"],
    },
}

# Historical rates supplied by the authors. Use only for the supplementary
# category estimates, never as input to the reported city summary.
REPAIR_RATES_PERCENT = {
    "Nanjing": {
        "MaxSpdlim": Decimal("5.23"),
        "MinSpdlim": Decimal("11.48"),
        "FollowDis": Decimal("9.73"),
        "LateralDis": Decimal("2.11"),
        "LaneChange": Decimal("4.26"),
        "ContinueLaneChange": Decimal("1.32"),
        "RoadMarking": Decimal("8.65"),
        "Overtake": Decimal("6.00"),
    },
    "Changchun": {
        "MaxSpdlim": Decimal("9.45"),
        "MinSpdlim": Decimal("14.13"),
        "FollowDis": Decimal("9.12"),
        "LateralDis": Decimal("1.31"),
        "LaneChange": Decimal("2.26"),
        "ContinueLaneChange": Decimal("3.32"),
        "RoadMarking": Decimal("7.48"),
        "Overtake": Decimal("9.00"),
    },
}


def round_half_up(value: Decimal) -> int:
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def read_event_nums(path: Path) -> tuple[list[str], str]:
    """Return non-empty event_num values and an optional read error."""
    lines = None
    decode_errors = []
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            lines = path.read_text(encoding=encoding, errors="strict").splitlines()
            break
        except UnicodeDecodeError as exc:
            decode_errors.append(f"{encoding}: {exc}")
        except Exception as exc:
            return [], f"{type(exc).__name__}: {exc}"
    if lines is None:
        return [], " | ".join(decode_errors)

    header_index = None
    header_fields = None
    for index, line in enumerate(lines):
        fields = next(csv.reader([line])) if line.strip() else []
        if "event_num" in fields or (
            "start_idx" in fields and fields and not fields[0].strip()
        ):
            header_index = index
            header_fields = fields
            if not header_fields[0].strip():
                header_fields[0] = "event_num"
            break

    if header_index is None:
        if not any(line.strip().lstrip("\ufeff") for line in lines):
            return [], ""
        return [], "event_num header not found"

    reader = csv.DictReader(lines[header_index + 1 :], fieldnames=header_fields)
    event_nums = []
    for row in reader:
        value = (row.get("event_num") or "").strip()
        if value:
            event_nums.append(value)
    return event_nums, ""


def iter_selected_files(others_root: Path):
    # Keep the original segment-level selection. Files directly in a source
    # directory are outside the scope of this historical audit.
    for city, category_sources in SELECTED_EVENT_SOURCES.items():
        city_root = others_root / city
        for date_dir in sorted(path for path in city_root.iterdir() if path.is_dir()):
            for category in CATEGORY_ORDER:
                for source_name in category_sources[category]:
                    source_dir = date_dir / source_name
                    try:
                        with os.scandir(source_dir) as entries:
                            segments = sorted(Path(e.path) for e in entries if e.is_dir())
                    except FileNotFoundError:
                        continue
                    for segment in segments:
                        for events_file in sorted(segment.glob("*_events.csv")):
                            yield city, category, source_name, events_file


def load_released_counts(path: Path) -> dict[tuple[str, str], int]:
    output = {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            key = (row["city"], row["category"])
            if key in output:
                raise ValueError(f"Duplicate city and category in inventory: {key}")
            output[key] = int(row["total_events"])
            if output[key] < 0:
                raise ValueError(f"Negative release count for {key}")
    expected = {(city, cat) for city in MANUSCRIPT_COUNTS for cat in CATEGORY_ORDER}
    if set(output) != expected:
        raise ValueError(
            f"Inventory groups differ: missing {sorted(expected - output.keys())}, "
            f"unexpected {sorted(output.keys() - expected)}"
        )
    return output


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, result: dict) -> None:
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--others-root",
        type=Path,
        help="Additionally audit selected pre-release zEvent rows under Changchun and Nanjing.",
    )
    parser.add_argument("--inventory", type=Path, default=DEFAULT_INVENTORY)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    return parser.parse_args()


def initial_counts_by_city(source_rows: list[dict]) -> dict[str, int]:
    counts = Counter()
    seen = set()
    for row in source_rows:
        city, category, source = row["city"], row["category"], row["zEvent_source"]
        key = (city, category, source)
        if source not in SELECTED_EVENT_SOURCES.get(city, {}).get(category, ()):
            raise ValueError(f"Unexpected event source: {key}")
        if key in seen:
            raise ValueError(f"Duplicate event source: {key}")
        seen.add(key)
        count = int(row["source_rows"])
        if count < 0:
            raise ValueError(f"Negative source count for {key}")
        counts[city] += count
    if dict(counts) != EXPECTED_INITIAL:
        raise ValueError(f"Initial city counts differ from TLCD 1.0: {dict(counts)}")
    return dict(counts)


def summarize_curation(initial_counts: dict[str, int], released_counts: dict[tuple[str, str], int]):
    rows = []
    for city, review in MANUSCRIPT_COUNTS.items():
        initial = initial_counts[city]
        removed = initial - review.reviewed
        if removed < 0 or review.reviewed <= 0:
            raise ValueError(f"{city}: invalid number of events entering manual review")
        released = sum(released_counts[city, category] for category in CATEGORY_ORDER)
        if released != review.retained:
            raise ValueError(
                f"{city}: inventory contains {released} events, "
                f"but the manuscript reports {review.retained} retained events"
            )
        if review.excluded < 0 or review.reviewed != released + review.excluded:
            raise ValueError(f"{city}: reviewed must equal released plus excluded after review")
        if not 0 <= review.repaired <= released:
            raise ValueError(f"{city}: repaired records must be a subset of released events")
        rows.append({
            "city": city,
            "initially_recorded_events": initial,
            "removed_before_processing": removed,
            "reviewed_events": review.reviewed,
            "excluded_after_review": review.excluded,
            "released_events": released,
            "repaired_events": review.repaired,
            "retention_percent_of_reviewed": f"{100 * released / review.reviewed:.2f}",
        })

    result = {
        "counting_grain": "city",
        "initial_source": "source_row_counts.csv, summed by city",
        "review_source": "TLCD 1.0, Technical Validation, Manual review and event curation",
        "release_source": "01_city_category.csv, summed by city and checked against the manuscript",
        "preprocessing_removals": (
            "Limited staff availability led to removals before any processing or manual review. "
            "For each city, the removal count is the initial count minus the reviewed count."
        ),
        "non_release_scope": "Removals before processing plus exclusions after review.",
        "repair_scope": "Repaired events are included in released events.",
        "retention_formula": "100 * released_events / reviewed_events",
    }
    for key, expected in EXPECTED_TOTALS.items():
        result[key] = sum(row[key] for row in rows)
        if result[key] != expected:
            raise ValueError(f"{key}: expected {expected} events, found {result[key]}")
    result["not_released_events"] = result["removed_before_processing"] + result["excluded_after_review"]
    if result["not_released_events"] + result["released_events"] != result["initially_recorded_events"]:
        raise ValueError("Released and unreleased counts must sum to the initial count")
    result["retention_percent_of_reviewed"] = round(100 * result["released_events"] / result["reviewed_events"], 1)
    return rows, result


def estimate_repairs(released_counts: dict[tuple[str, str], int]) -> list[dict]:
    estimates = []
    for city in MANUSCRIPT_COUNTS:
        for category in CATEGORY_ORDER:
            released = released_counts[city, category]
            rate = REPAIR_RATES_PERCENT[city][category]
            estimates.append({
                "city": city,
                "category": category,
                "released_events": released,
                "historical_repair_rate_percent": f"{rate:.2f}",
                "estimated_repaired_events": round_half_up(Decimal(released) * rate / 100),
            })
    return estimates


def audit_source_rows(others_root: Path):
    counts = Counter()
    files = Counter()
    empty_files = 0
    duplicates = []

    def load_selected(item):
        return item, read_event_nums(item[-1])

    with ThreadPoolExecutor(max_workers=12) as executor:
        for (city, category, source, path), (nums, error) in executor.map(
            load_selected, iter_selected_files(others_root)
        ):
            if error:
                raise RuntimeError(f"Failed to read {path.relative_to(others_root)}: {error}")
            key = (city, category, source)
            files[key] += 1
            counts[key] += len(nums)
            if not nums:
                empty_files += 1
            if len(nums) != len(set(nums)):
                duplicates.append(path.relative_to(others_root).as_posix())

    for city in SELECTED_EVENT_SOURCES:
        if not any(key[0] == city for key in files):
            raise ValueError(f"No selected source files found for {city}")
    rows = [
        {
            "city": city,
            "category": category,
            "zEvent_source": source,
            "source_rows": count,
            "events_files_scanned": files[city, category, source],
        }
        for (city, category, source), count in sorted(counts.items())
    ]
    result = {
        "counting_grain": "Rows with a non-empty event_num in selected segment-level files",
        "file_pattern": "<city>/<date>/<selected_source>/<segment>/*_events.csv",
        "source_rows": sum(counts.values()),
        "events_files_scanned": sum(files.values()),
        "empty_events_files": empty_files,
        "duplicate_event_num_files": duplicates,
        "read_errors": [],
        "selected_sources": SELECTED_EVENT_SOURCES,
    }
    return rows, result


def main() -> None:
    args = parse_args()
    released_counts = load_released_counts(args.inventory)
    if args.others_root is not None:
        source_rows, source_qa = audit_source_rows(args.others_root)
    else:
        with DEFAULT_SOURCE_COUNTS.open("r", encoding="utf-8-sig", newline="") as handle:
            source_rows = list(csv.DictReader(handle))
    rows, result = summarize_curation(initial_counts_by_city(source_rows), released_counts)
    estimates = estimate_repairs(released_counts)

    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "candidate_release_repair_counts.csv", rows)
    write_json(out / "candidate_count_qa.json", result)
    write_csv(out / "repair_estimates_by_category.csv", estimates)
    print(json.dumps(result, indent=2))
    if args.others_root is not None:
        write_csv(out / "source_row_counts.csv", source_rows)
        write_json(out / "source_row_qa.json", source_qa)
        print(f"Selected source rows: {source_qa['source_rows']}")


if __name__ == "__main__":
    main()
