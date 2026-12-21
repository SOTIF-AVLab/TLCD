# Statistics and quality-control summaries

[TLCD 1.0](https://doi.org/10.57760/sciencedb.017qa) contains **5,173 events** across eight categories. The final event labels identify 3,457 compliant events and 1,716 violations. Of the released events, 3,027 were recorded in autonomous mode and 2,146 in manual mode.

| Topic | Tables |
| --- | --- |
| [Event composition](dataset_event_statistics.md) · [Figure 4](../manuscript/figures/fig4.png) | [City and category](01_city_category.csv) · [City and provision](01_city_article.csv) · [Compliance](02_category_compliance.csv) · [Driving mode](03_category_driving.csv) · [Joint counts](04_category_combination.csv) |
| [Subtypes and contexts](scene_diversity_statistics.md) · [Figure 5](../manuscript/figures/fig5.png) | [Primary subtypes](scene_diversity/category_scene_counts.csv) · [Context counts](scene_diversity/special_scene_matrix_counts.csv) · [All scene tables](scene_diversity/) |
| [Manual review](technical_validation/README.md#manual-review-and-event-curation) | [Candidate and release counts](technical_validation/candidate_release_repair_counts.csv) · [Repairs](technical_validation/README.md#repairs-to-retained-records) |
| [Video validation](technical_validation/README.md#video-validation) | [Timing for all 36,211 videos](technical_validation/video_metadata_file_audit.csv) · [Sample decoding](../samples/validation_summary.json) |
| [Overtaking example](technical_validation/README.md#overtaking-example) · [Figure 6](../manuscript/figures/fig6.png) | [Time series](technical_validation/temporal_consistency_case_source.csv) · [Cross-file checks](technical_validation/temporal_consistency_case_qa.json) |

Each event counts once in the composition tables except in the city and provision table, which counts one pair for every provision in `Article.ID`. Its 5,470 pairs use the final event label from `Result.Compliance_label`.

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
