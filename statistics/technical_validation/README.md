# Technical validation

## Manual review and event curation

We recorded **11,978 candidate events** during road tests. Limited staff time for manual review led us to remove **4,000 events** before offline processing or review.

In the first round of quality control, reviewers classified each of the remaining **7,978 events** as ready to retain, potentially repairable or unsuitable for release. After all reviews, they excluded 2,805 events and retained **5,173 events**, including 303 repaired records.

| City | Initially recorded | Removed before processing | Reviewed | Excluded after review | Retained | Repaired among retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Changchun | 3,491 | 1,500 | 1,991 | 584 | 1,407 | 100 |
| Nanjing | 8,487 | 2,500 | 5,987 | 2,221 | 3,766 | 203 |
| **Total** | **11,978** | **4,000** | **7,978** | **2,805** | **5,173** | **303** |

The earlier table combined both stages in a single count of **6,805** events absent from the release (4,000 + 2,805). The [updated CSV](candidate_release_repair_counts.csv) separates these stages. The retention rate of **64.8%** uses all 7,978 reviewed events as its denominator. See the [combined totals](candidate_count_qa.json).

**Future releases.** We plan to process and review the 4,000 events removed before processing and include those that meet the quality criteria in future versions of TLCD. These events are outside the current release.

## Independent review and reassessment of potential repairs

We sampled **800 events (10.03%)** from the 7,978 reviewed events in proportion to the size of each of the eight event categories. A different reviewer independently assessed each sampled event without seeing the first reviewer’s decisions or the monitoring system’s automated compliance verdict.

| Decision | Agreements before discussion | Agreement rate | Disagreements |
| --- | ---: | ---: | ---: |
| Initial assessment (retain, consider repair or exclude) | 713 of 800 | 89.13% | 87 |
| Whether the vehicle complied with the applicable rule | 791 of 800 | 98.88% | 9 |

Of the 87 disagreements about data quality, 79 concerned whether a repair was feasible and eight resulted from reviewer error. All nine disagreements about compliance arose from interpretation errors. The two reviewers jointly checked each of these nine events and agreed on the final label.

All 79 cases involving repair feasibility were among the **673 events** initially marked as potentially repairable. These disagreements prompted a separate cross-review of all 673 events, including those already sampled. Reviewers confirmed that 303 could be repaired and retained them after correction. The other 370 were among the 2,805 exclusions because the reviewers could not agree that these events could be reliably repaired.

These figures come from manual review summaries. Individual paired assessments are unavailable, so the validation script cannot reconstruct reviewer agreement.

## How to check the counts

The [validation script](../../code/validation/stat_technical_validation.py) sums [source rows](source_row_counts.csv) and [released records](../01_city_category.csv) by city. The numbers reviewed, excluded after review and repaired come from the manuscript's Technical Validation section. For each city, the number removed before processing is the difference between the initial and reviewed counts. The script checks that the reviewed count equals the sum of retained and excluded events and that the released inventory agrees with the reported totals.

The repository contains no review ledger that identifies individual candidates or gives candidate and exclusion counts by category. [Category-level repair estimates](repair_estimates_by_category.csv) come from multiplying released counts by historical repair percentages supplied by the authors and rounding each result to the nearest event, with halves rounded up. These estimates are separate from the reported city totals.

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

The `samples-v1.1` check covers **16 events and all 112 sample videos**, not the complete dataset. See [`samples/validation_summary.json`](../../samples/validation_summary.json) and the per-video [`samples/video_validation.csv`](../../samples/video_validation.csv).

All 112 videos were completely decoded and checked as H.264/AVC at 30 Hz, with dimensions matching their camera parameter entries and decoded-frame counts matching `floor(30T + 0.5)`. The maximum absolute video/event duration difference was 0.0166667 s. These checks were also reproduced using [`audit_final_videos.py`](../../code/video_processing/audit_final_videos.py) on the public sample contents. They do not establish absence of missed redactions, annotation correctness, or original frame-level sensor synchronization.

To run these checks on a dataset directory, see the checker's [usage and environment](../../code/video_processing/README.md#current-h264-release-checker).
