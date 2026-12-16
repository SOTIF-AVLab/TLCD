# Technical validation

## Manual review and event curation

Reviewers examined **7,978 candidate events** and retained **5,173 (64.8%)** for release.
They excluded **2,805**. Of the retained records, **303** underwent repair.

| City | Candidates | Retained | Excluded | Repaired among retained |
| --- | ---: | ---: | ---: | ---: |
| Changchun | 1,991 | 1,407 | 584 | 100 |
| Nanjing | 5,987 | 3,766 | 2,221 | 203 |

[`candidate_release_repair_counts.csv`](candidate_release_repair_counts.csv) reports the city totals from “Manual review and event curation” in the manuscript’s Technical Validation section. Each candidate was either retained or excluded. Count repaired records only once, within the retained group.

The [validation script](../../code/validation/stat_technical_validation.py) records the reported city totals in `MANUSCRIPT_COUNTS`. It sums the eight categories in [the release inventory](../01_city_category.csv) for each city and checks those sums against the reported retained counts. It also checks that the two outcomes sum to the candidate count and that repaired counts fall within the retained counts. [The summary](candidate_count_qa.json) gives the combined totals.

The repository contains no review ledger that identifies individual candidates or gives candidate and exclusion counts by category. [Category-level repair estimates](repair_estimates_by_category.csv) come from multiplying released counts by historical repair percentages supplied by the authors and rounding each result to the nearest event, with halves rounded up. These estimates are separate from the reported city totals.

To regenerate the city table, summary and repair estimates, run this command from the repository root.

```sh
python3 code/validation/stat_technical_validation.py
```

## Selected source rows

An earlier version of the table labeled **11,978** rows in selected processing files as candidates and calculated **6,805** exclusions by subtracting the release count. Those files do not establish which events entered manual review. The available records cannot explain the difference of 4,000 between the source row count and the reported candidate count.

[Source row counts](source_row_counts.csv) and [scan details](source_row_qa.json) preserve this separate audit. It counts rows with a nonempty `event_num` in files matching `<city>/<date>/<selected_source>/<segment>/*_events.csv`. It skips files directly under a source directory and does not deduplicate rows across sources. Only sources with matching files appear in the CSV.

The following optional command repeats the scan using the original processing directories, which are outside this repository. Omit `--others-root` to leave both source audit files unchanged.

```sh
python3 code/validation/stat_technical_validation.py --others-root /path/to/others
```

## Video validation

The `samples-v1.1` check covers **16 events and all 112 sample videos**, not the complete dataset. See [`samples/validation_summary.json`](../../samples/validation_summary.json) and the per-video [`samples/video_validation.csv`](../../samples/video_validation.csv).

All 112 videos were completely decoded and checked as H.264/AVC at 30 Hz, with dimensions matching their camera parameter entries and decoded-frame counts matching `floor(30T + 0.5)`. The maximum absolute video/event duration difference was 0.0166667 s. These checks were also reproduced using [`audit_final_videos.py`](../../code/video_processing/audit_final_videos.py) on the public sample contents. They do not establish absence of missed redactions, annotation correctness, or original frame-level sensor synchronization.

To run these checks on a dataset directory, see the checker's [usage and environment](../../code/video_processing/README.md#current-h264-release-checker).
