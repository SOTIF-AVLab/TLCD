# TLCD 1.0

**A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring**

[中文说明](README_zh-CN.md) · [Dataset guide](DATASET_INFO.md) · [Field dictionary](DatasetInfo.md) · [Camera parameters](CAMERA_PARAMETERS.md) · [Code](code/) · [Statistics](statistics/) · [Manuscript materials](manuscript/)

**[Full dataset on ScienceDB · 10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)** &nbsp; | &nbsp; **[16 sample events on GitHub](samples/README.md#download)**

When does a traffic rule apply, and what evidence supports a compliance judgement? TLCD 1.0 links each reviewed driving event to the applicable legal provisions, frame-level trigger states, measured values and thresholds. Researchers can examine the same manoeuvre in seven camera views and trace the decision using vehicle motion, surrounding traffic and road information.

The **5,173 events** cover **eight categories** and **17 legal provisions**. The dataset includes 3,766 events from Nanjing and 1,407 from Changchun, China.

## Getting started

- **Explore one event.** Download the [Changchun lane-change example](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.1/TLCD_sample_Changchun_05_LaneChange.zip). Open `*_record.json` to check `DrivingMode` and `Result.Compliance_label`. In `*_EvidenceChain.csv`, find the frames where the rule was triggered. Match `event_time` across the four CSV files to inspect the vehicle and road conditions at those instants.
- **Compare examples.** The [sample guide](samples/README.md) lists checksums and validation results for one event per city and category. Each ZIP includes all seven videos, the structured files, camera parameters and documentation.
- **Work with all events.** Follow the [ScienceDB DOI](https://doi.org/10.57760/sciencedb.017qa) for the full dataset and its version information. Cloning this repository gives you the documentation, processing code and summary statistics. The sample ZIPs are hosted separately in GitHub Releases.

## Road tests and event recording

The FAW Hongqi EH7 test vehicle carried seven cameras, three LiDARs, five millimetre-wave radars, a GNSS/INS unit and an onboard computer. The dataset provides fused object tracks and road and lane information from the vehicle interface. Raw LiDAR, radar and GNSS/INS measurements and continuous trip videos are outside the release.

![Figure 1. Hongqi EH7 test vehicle and sensor layout](manuscript/figures/fig1.png)

**Table 2. Driving mileage and duration of TLCD 1.0** · [Download CSV](statistics/table2_road_tests.csv)

| Collection site | Manual (km) | Autonomous (km) | Total (km) | Manual (h) | Autonomous (h) | Total (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nanjing | 776.33 | 573.81 | 1,350.14 | 11.34 | 8.36 | 19.70 |
| Changchun | 51.01 | 633.79 | 684.80 | 1.73 | 7.98 | 9.71 |
| **Total** | **827.34** | **1,207.60** | **2,034.94** | **13.07** | **16.34** | **29.41** |

Distances and durations cover the [complete road tests](DATASET_INFO.md#collection-boundary), including driving outside the released event windows.

**Figure 3. Road-test coverage.** The routes cover highways and urban expressways in Nanjing (left) and Changchun (right). Red points mark the local coordinate origins.

![Figure 3. Nanjing and Changchun road-test routes over satellite imagery](manuscript/figures/fig3.png)

*Basemap for Figure 3 only — [Sentinel-2 cloudless](https://s2maps.eu) by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2024).*

**Figure 4. From a rule trigger to a reviewed event.** A Raspberry Pi evaluated rule conditions at 100 Hz. When a rule was triggered, the recording computer retrieved the preceding observations from rolling buffers and retained the subsequent data for a category-specific interval. Reviewers checked the signals, evidence and videos before confirming the final label. Text from a vision–language model (VLM) provides supplementary descriptions and driving suggestions.

![Figure 4. Online monitoring, event recording, offline processing and manual review](manuscript/figures/fig4.png)

## Inside an event

**Table 5. Dataset hierarchy and file contents.** The full dataset is organised by city, category, source segment and event. A segment name identifies the source and its start and end times. The eight category folders run from `01_MaxSpdlim` to `08_Overtake`.

```text
Dataset/
├── DatasetInfo.md
├── camera_parameters.json
└── <Changchun_valid or Nanjing_valid>/
    └── <event-category>/
        └── <source-segment>/
            └── event_XX/
                ├── *_EgoInfo.csv
                ├── *_ObjInfo.csv
                ├── *_MapInfo.csv
                ├── *_EvidenceChain.csv
                ├── *_record.json
                └── video/
                    └── video_*.mp4
```

| File | Time basis | Contents |
| --- | --- | --- |
| [`DatasetInfo.md`](DatasetInfo.md) | Dataset | Field definitions and provision identifiers |
| [`camera_parameters.json`](camera_parameters.json) | Camera set | Intrinsics, distortion coefficients and extrinsics, selected by `camera_set_id` |
| `*_EgoInfo.csv` | 100 Hz | Ego position, heading and velocity |
| `*_ObjInfo.csv` | 100 Hz | Attributes and motion of up to 30 fused objects |
| `*_MapInfo.csv` | 100 Hz | Road, lane, speed-limit and lane-marking information |
| `*_EvidenceChain.csv` | 100 Hz | Trigger and compliance states, thresholds and supporting measurements |
| `*_record.json` | One per event | Metadata, driving mode, applicable provisions, reviewed label and auxiliary VLM text |
| `video/video_*.mp4` | 30 Hz | Seven H.264/AVC videos covering six viewing directions |

For video geometry, match the event's `camera_set_id` and the video's tag using the [camera guide](CAMERA_PARAMETERS.md). The four CSV files share `event_time` in seconds. Use elapsed time to relate video frames to the 100 Hz records.

## Event composition

**Figure 5. Distribution of the 5,173 retained events.** The dataset includes 3,027 autonomous and 2,146 manual driving events. Each event contributes once to the table below. An event can involve several provisions, so [provision-level statistics](statistics/01_city_article.csv) count 5,470 event–provision pairs.

![Figure 5. Event distribution by city, category, driving mode and compliance](manuscript/figures/fig5.png)

| Event category | Events | Compliant | Violations |
| --- | ---: | ---: | ---: |
| Maximum speed limit | 1,314 | 562 | 752 |
| Minimum speed limit | 408 | 295 | 113 |
| Following distance | 581 | 69 | 512 |
| Lateral distance | 1,263 | 1,211 | 52 |
| Lane change | 806 | 703 | 103 |
| Continuous lane change | 97 | 74 | 23 |
| Road-marking compliance | 652 | 509 | 143 |
| Overtaking | 52 | 34 | 18 |
| **Total** | **5,173** | **3,457** | **1,716** |

**Released events per 100 km** · [Download CSV](statistics/05_released_events_per_100km.csv)

Each released event counts once. We use the corresponding road-test distance in Table 2 for each column. The city columns combine both driving modes, and the driving-mode columns combine both cities.

| Event category | Nanjing | Changchun | Autonomous driving | Manual driving | Overall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Maximum speed limit | 74.44 | 45.12 | 25.84 | 121.11 | 64.57 |
| Minimum speed limit | 14.00 | 31.98 | 27.00 | 9.91 | 20.05 |
| Following distance | 29.26 | 27.16 | 39.58 | 12.45 | 28.55 |
| Lateral distance | 74.14 | 38.26 | 74.78 | 43.51 | 62.07 |
| Lane change | 43.48 | 31.98 | 45.13 | 31.55 | 39.61 |
| Continuous lane change | 5.70 | 2.92 | 3.56 | 6.53 | 4.77 |
| Road-marking compliance | 35.03 | 26.14 | 33.21 | 30.34 | 32.04 |
| Overtaking | 2.89 | 1.90 | 1.57 | 3.99 | 2.56 |
| **Total** | **278.93** | **205.46** | **250.66** | **259.39** | **254.21** |

For example, 3,766 released events from 1,350.14 km of road testing in Nanjing give 278.93 events per 100 km. Totals use the original counts and distances, so rounding can cause small differences from the sum of the displayed rates. [Calculation and source counts](statistics/README.md#released-events-per-100-km).

**Figure 6. Event subtypes and driving contexts.** The inner ring shows each category's share of all events. Each event has one of [34 primary subtypes](statistics/scene_diversity/category_scene_counts.csv). The percentages on the right use the corresponding category as the denominator. For example, the 806 lane-change events comprise 364 completed left changes, 356 completed right changes and 86 cases of line overlap without a completed lane change.

The bars on the left show [contextual labels](statistics/scene_diversity/special_scene_matrix_counts.csv) as shares of all 5,173 events. An event may have several such labels or none. Reviewers defined the categories, checked the preliminary script assignments against the signals, evidence and videos, and confirmed each event's final labels.

![Figure 6. Eight categories, primary subtypes and overlapping road and traffic contexts](manuscript/figures/fig6.png)

## Cross-city evaluation

The [example split](splits/) keeps all events recorded in the same city on the same day together. Use the 3,766 Nanjing events for five-fold cross-validation by recording day. Reserve all 1,407 Changchun events for the final test. Repeated visits can cover the same roads on different days.

[Event assignments](splits/cross_city_split.csv) · [Reproduction script](splits/generate_splits.py) · [Counts for each fold](splits/README.md#folds)

## Review and validation

We recorded **11,978 candidate events**. Because staff time for manual review was limited, we removed 4,000 events before offline processing and review. We reviewed the remaining **7,978 events**, excluded 2,805 and retained **5,173** (64.8% of those reviewed). Of the [303 repaired records](statistics/technical_validation/README.md#repairs-to-retained-records), 123 had a change in the final compliance label and 180 retained their original label. See the [city-level counts](statistics/technical_validation/candidate_release_repair_counts.csv) and [counting notes](statistics/technical_validation/README.md).

**Future releases.** We plan to process and review the 4,000 events removed at the outset and add those that meet the dataset's quality criteria in future releases.

All 5,173 retained records have a driving mode, compliance label and applicable provision information. The [timing audit](statistics/technical_validation/README.md#video-validation) covered all 36,211 videos. After aligning each time axis to its first sample, 99.981% of video frames fell within the CSV time range. All 112 videos in the 16 sample archives passed a separate [full decoding check](samples/validation_summary.json).

## Code and documentation

The [processing code](code/) starts with event-level observations. S5 produces the ego, object and map files, S6 constructs the evidence chain, and S7 assembles the event record. [Historical corrections](code/event_processing/patches/) are documented separately. See [code availability](CODE_AVAILABILITY.md) for dependencies, video processing, VLM-assisted review and the scope of the published scripts.

```bash
git clone https://github.com/SOTIF-AVLab/TLCD.git
cd TLCD
python3 code/validation/stat_technical_validation.py
```

This command checks the manuscript's city totals against the [released inventory](statistics/01_city_category.csv) and regenerates the review summary without downloading any videos.

## Citation and licence

Wang, H. & Zhao, C. (2026). *A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring*. Science Data Bank (ScienceDB). [https://doi.org/10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)

The dataset licence is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Consult the ScienceDB record for the version you use. The dataset licence does not cover repository software or third-party basemap imagery. For sample-based analyses, record the release tag and archive checksum.

## Team

TLCD was developed by the Safety Of The Intended Functionality (SOTIF) research team at the School of Vehicle and Mobility, Tsinghua University, and the Tsinghua Intelligent Vehicle Design and Safety Research Institute. We thank the contributors who supported vehicle integration, road testing, rule formalisation, data processing and manual review.
