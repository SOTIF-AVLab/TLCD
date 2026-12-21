# Technical validation

## Manual review and event curation

We recorded **11,978 candidate events** during road tests. Limited staff time for manual review led us to remove **4,000 events** before offline processing or review.

In the first round of quality control, reviewers classified each of the remaining **7,978 events** as ready to retain, potentially repairable or unsuitable for release. After all reviews, they excluded 2,805 events and retained **5,173 events**, including 303 repaired records.

| City | Initially recorded | Removed before processing | Reviewed | Excluded after review | Retained | Repaired among retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Changchun | 3,491 | 1,500 | 1,991 | 584 | 1,407 | 100 |
| Nanjing | 8,487 | 2,500 | 5,987 | 2,221 | 3,766 | 203 |
| **Total** | **11,978** | **4,000** | **7,978** | **2,805** | **5,173** | **303** |

The [city totals](candidate_release_repair_counts.csv) and [combined counts](candidate_count_qa.json) give a retention rate of **64.8%** (5,173 of 7,978 reviewed events).

**Future releases.** We plan to review the 4,000 events removed before processing and add those that meet the quality criteria.

## Independent review and reassessment of potential repairs

We sampled **800 events (10.03%)** from the 7,978 reviewed events in proportion to the size of each of the eight event categories. A different reviewer independently assessed each sampled event without seeing the first reviewer’s decisions or the monitoring system’s automated compliance verdict.

| Decision | Agreements before discussion | Agreement rate | Disagreements |
| --- | ---: | ---: | ---: |
| Initial assessment (retain, consider repair or exclude) | 713 of 800 | 89.13% | 87 |
| Whether the vehicle complied with the applicable rule | 791 of 800 | 98.88% | 9 |

Of the 87 disagreements about data quality, 79 concerned whether a repair was feasible and eight resulted from reviewer error. All nine disagreements about compliance arose from interpretation errors. The two reviewers jointly checked each of these nine events and agreed on the final label.

A second reviewer reassessed all **673 records** initially flagged for repair, including the 79 disputed cases. The reviewers agreed that 303 could be reliably repaired. The other 370 were among the 2,805 exclusions.

The agreement counts come from manual review summaries. Individual paired ratings are unavailable.

## Repairs to retained records

Reviewers corrected upstream signals in **303 records**. The corrections changed the final compliance label in **123**. In the remaining **180**, the label stayed the same. Each record appears in one row of the table.

| Records | Upstream signals | Affected variables in `EvidenceChain.csv` | `Result.Compliance_label` in `record.json` |
| ---: | --- | --- | --- |
| 63 | Corrected | Unchanged | Unchanged |
| 117 | Corrected | Updated | Unchanged |
| 123 | Corrected | Updated | Changed |

The 63 signal-only corrections did not affect any evidence-chain variable. The most common error was assigning the wrong speed limit after misidentifying the ego vehicle’s lane. Other errors included applying a 40 km/h limit for an upcoming ramp to the main carriageway, misclassifying lane markings and missing signs advising drivers to slow down in work zones or on ascents and descents.

For an example of how a correction propagates, see the [lane and speed-limit correction script](../../code/event_processing/patches/S15_correct_maxspdlim_mapinfo.py) and the [script that updates the evidence chain and regenerates event summaries](../../code/event_processing/patches/S16_correct_maxspdlim_evidence_json.py). The counts above come from the manual review totals.

## How to check the counts

The [validation script](../../code/validation/stat_technical_validation.py) sums [source rows](source_row_counts.csv) and [released records](../01_city_category.csv) by city. It checks the release inventory against the reported city totals and verifies that retained and excluded counts sum to the number reviewed. Subtracting reviewed from recorded events gives the number removed before processing.

The [category-level repair estimates](repair_estimates_by_category.csv) use historical repair percentages multiplied by released counts and rounded to the nearest event (halves up). These estimates are separate from the observed repair totals. The repository contains no individual review ledger or category-level exclusion counts.

To regenerate the city table, summary and repair estimates, run this command from the repository root.

```sh
python3 code/validation/stat_technical_validation.py
```

## Selected source rows

[Source row counts](source_row_counts.csv) and [scan details](source_row_qa.json) document the initial count. The scan counts rows with a nonempty `event_num` in files matching `<city>/<date>/<selected_source>/<segment>/*_events.csv`. It skips files directly under a source directory and does not deduplicate rows across sources. Only sources with matching files appear in the CSV.

The following optional command repeats the scan using the original processing directories, which are outside this repository. Omit `--others-root` to leave both source audit files unchanged.

```sh
python3 code/validation/stat_technical_validation.py --others-root /path/to/others
```

## Video validation

### Timing across all 5,173 events

The [timing table](video_metadata_file_audit.csv) covers 36,211 H.264/AVC videos. For each event we verified that all seven views had the same 30 Hz playback timeline and that all four CSV files shared the same 100 Hz `event_time` values.

- **Duration.** For each video we compared frame count divided by 30 with the interval between the two millisecond timestamps in `*_record.json`. The median absolute difference was 0 ms and the maximum was 16.67 ms, half a frame.
- **Frame matching.** We set the first video presentation timestamp and the first CSV sampling time to zero separately. Of 9,133,117 frames, 9,131,381 (99.981%) fell within the CSV time range. For these frames the nearest CSV sample was at most 3.33 ms away.

The CSV groups events by JSON duration in milliseconds, row count per CSV and frame count per video. Each row gives totals across all seven views. The `exact` column counts frames at a CSV sampling time and is included in `covered`. The `outside` column counts frames beyond the CSV time range.

For a CSV with `N` rows, the last sample occurs at `(N − 1) / 100` seconds after zeroing. A frame with zero-based index `k` falls within the time range if `10k ≤ 3(N − 1)`. Every third frame in that range coincides with a sample. The others differ by 1/300 s.

Run this from the repository root to reproduce the totals from the grouped CSV.

```bash
python3 code/validation/audit_video_timing.py --groups statistics/technical_validation/video_metadata_file_audit.csv
```

The [validation instructions](../../code/validation/README.md) also show how to repeat the timestamp checks on the event files. The separate [inventory](dataset_integrity_event_audit.csv) used [video mode `skip`](dataset_integrity_summary.json). Its legacy `video_duration_within_one_frame` column contains a default `False` for unchecked files. Use the timing table above for duration results.

### Decoding the public sample videos

The [sample summary](../../samples/validation_summary.json) and [per-video results](../../samples/video_validation.csv) cover the 16 events in `samples-v1.1`. All 112 videos decoded at 30 Hz with the expected dimensions and frame counts. The [release checker](../../code/video_processing/README.md#current-h264-release-checker) verifies these properties using the camera parameter set and the event window in the record JSON.
