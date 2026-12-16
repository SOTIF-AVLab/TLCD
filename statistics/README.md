# Statistics and quality-control summaries

We recorded 11,978 candidate events and removed 4,000 before processing. Reviewers examined 7,978 events, excluded 2,805 and retained **5,173** for the [ScienceDB dataset](https://doi.org/10.57760/sciencedb.017qa). The [city-level summary](technical_validation/candidate_release_repair_counts.csv) and [counting notes](technical_validation/README.md) distinguish the two stages and identify the 303 repairs within the retained set.

A separate [inventory check](qa_summary.json) counted 5,174 directories, including one without a record JSON. The following tables use the 5,173 event records.

The composition tables use the driving mode and final compliance label in each of the 5,173 event records. They include 3,457 compliant events and 1,716 violations. The road-test mileage and duration follow the manuscript table reproduced in [`DATASET_INFO.md`](../DATASET_INFO.md#collection-boundary).

- `dataset_event_statistics.md`: event composition by city, category, provision, driving mode, and compliance label.
- `scene_diversity_statistics.md`: primary event subtypes and non-exclusive contextual attributes.
- `qa_summary.json`: machine-readable inventory and completeness checks.
- `01_city_article.csv`–`04_category_combination.csv`: compact tables used to generate the dataset-composition figure.
- `scene_diversity/`: compact subtype and contextual-label tables used to reproduce the scene-diversity figure.
- [`technical_validation/`](technical_validation/): technical-validation reports and an explanation of the video checks covering the 16 public sample events.

Statistics count each valid `record.json` as one event record. When an event applies to multiple legal provisions, provision-level tables count one event–provision pair per applicable provision, giving 5,470 pairs.
