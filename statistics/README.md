# Statistics and quality-control summaries

We recorded 11,978 candidate events and removed 4,000 before processing. Reviewers examined 7,978 events, excluded 2,805 and retained **5,173** for the [ScienceDB dataset](https://doi.org/10.57760/sciencedb.017qa). The [city-level summary](technical_validation/candidate_release_repair_counts.csv) and [counting notes](technical_validation/README.md) distinguish the two stages and identify the 303 repairs within the retained set.

A separate [inventory check](qa_summary.json) counted 5,174 directories, including one without a record JSON. The following tables use the 5,173 event records.

The composition tables use the driving mode and final compliance label in each of the 5,173 event records. They include 3,457 compliant events and 1,716 violations. The road-test mileage and duration follow the manuscript table reproduced in [`DATASET_INFO.md`](../DATASET_INFO.md#collection-boundary).

- `dataset_event_statistics.md`: event composition by city, category, provision, driving mode, and compliance label.
- `scene_diversity_statistics.md`: primary event subtypes and non-exclusive contextual attributes.
- `qa_summary.json`: machine-readable inventory and completeness checks.
- `01_city_article.csv`–`04_category_combination.csv`: compact tables used to generate the dataset-composition figure.
- `scene_diversity/`: compact subtype and contextual-label tables used to reproduce the scene-diversity figure.
- [`technical_validation/`](technical_validation/): technical-validation reports, including [timing checks for all 36,211 videos](technical_validation/README.md#video-validation) and separate decoding checks for the 16 public sample events.

Statistics count each valid `record.json` as one event record. When an event applies to multiple legal provisions, provision-level tables count one event–provision pair per applicable provision, giving 5,470 pairs.

## Released events per 100 km

The [rate table](05_released_events_per_100km.csv) uses all 5,173 released events. Each event counts once, even if several provisions apply. The [road-test distances and durations](table2_road_tests.csv) reproduce Table 2 in the manuscript and cover the full source trips.

**Released events per 100 km** = 100 × released event count ÷ road-test distance in km.

| Column | Source for the event count | Road-test distance (km) |
| --- | --- | ---: |
| Nanjing | [City counts](01_city_category.csv), both modes | 1,350.14 |
| Changchun | [City counts](01_city_category.csv), both modes | 684.80 |
| Autonomous driving | [Mode counts](03_category_driving.csv), both cities | 1,207.60 |
| Manual driving | [Mode counts](03_category_driving.csv), both cities | 827.34 |
| Overall | [Category totals](03_category_driving.csv), both cities and modes | 2,034.94 |

For each category, use the event count for that category and the full distance for the column. For example, the 312 maximum-speed-limit events recorded in autonomous mode give 100 × 312 ÷ 1,207.60 = 25.84 released events per 100 km. The overall rate is 100 × 5,173 ÷ 2,034.94 = 254.21. All rates, including totals, are rounded independently to two decimal places.

These rates describe the records retained in TLCD 1.0 after [event selection and review](technical_validation/README.md).
