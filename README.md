# TLCD 1.0

**A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring**

[中文说明](README_zh-CN.md) · [Dataset guide](DATASET_INFO.md) · [Field dictionary](DatasetInfo_EN.md) · [Camera parameters](CAMERA_PARAMETERS.md) · [Code](code/) · [Statistics](statistics/) · [Figures and tables](manuscript/)

**[Full dataset on ScienceDB · 10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)** &nbsp; | &nbsp; **[16 violation examples on GitHub](samples/README.md#download)**

When does a traffic rule apply, and what evidence supports a compliance judgement? TLCD 1.0 links each reviewed driving event to the applicable legal provisions, frame-level trigger states, measured values and thresholds. Researchers can examine the same manoeuvre in seven camera views and trace the decision using vehicle motion, surrounding traffic and road information.

The **5,173 events** cover **eight categories** and **17 legal provisions**. The dataset includes 3,766 events from Nanjing and 1,407 from Changchun, China.

## Getting started

Download the [Nanjing overtaking example](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_08_Overtake.zip) to reproduce Figure 6. The [sample guide](samples/README.md#download) includes one violation from each city in each of the eight categories, with the relevant provision and a timestamp to inspect.

## Road tests and event recording

**Figure 1. Data acquisition and event recording**

Panel **a** shows the seven cameras, three LiDARs and five millimetre-wave radars on the FAW Hongqi EH7 prototype. Panel **b** shows how the Raspberry Pi checks rules at 100 Hz and signals the industrial computer to save buffered vehicle data and video for an event.

![Figure 1 Sensor layout, recording hardware and data flow](manuscript/figures/fig1.png)

**Table 2. Driving mileage and duration of TLCD 1.0** · [Download CSV](statistics/table2_road_tests.csv)

| Collection site | Manual (km) | Autonomous (km) | Total (km) | Manual (h) | Autonomous (h) | Total (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nanjing | 776.33 | 573.81 | 1,350.14 | 11.34 | 8.36 | 19.70 |
| Changchun | 51.01 | 633.79 | 684.80 | 1.73 | 7.98 | 9.71 |
| **Total** | **827.34** | **1,207.60** | **2,034.94** | **13.07** | **16.34** | **29.41** |

**Figure 2. Road-test routes** The routes cover highways and urban expressways in Nanjing (left) and Changchun (right). Red dots mark the local coordinate origins.

![Figure 2 Road-test routes in Nanjing and Changchun](manuscript/figures/fig2.png)

**Figure 3. From rule triggers to reviewed events** Offline processing aligns video, motion and road information with the rule variables and thresholds. Reviewers examine these records together to determine the final label.

![Figure 3 Online monitoring, event recording and review](manuscript/figures/fig3.png)

## Inside an event

**Table 5. Dataset hierarchy and file contents**

```text
Dataset/
├── DatasetInfo.md
├── DatasetInfo_CN.md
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
| [`DatasetInfo.md`](DatasetInfo_EN.md), [`DatasetInfo_CN.md`](DatasetInfo.md) | Dataset | Field definitions and provision identifiers |
| [`camera_parameters.json`](camera_parameters.json) | Camera set | Intrinsics, distortion coefficients and extrinsics, selected by `camera_set_id` |
| `*_EgoInfo.csv` | 100 Hz | Ego position, heading and velocity |
| `*_ObjInfo.csv` | 100 Hz | Attributes and motion of up to 30 fused objects |
| `*_MapInfo.csv` | 100 Hz | Road, lane, speed-limit and lane-marking information |
| `*_EvidenceChain.csv` | 100 Hz | Trigger and compliance states, thresholds and supporting measurements |
| `*_record.json` | One per event | Metadata, driving mode, applicable provisions, reviewed label and auxiliary VLM text |
| `video/video_*.mp4` | 30 Hz | Seven H.264/AVC videos covering six viewing directions |

Use `camera_set_id` and each video tag to select the [camera parameters](CAMERA_PARAMETERS.md). Each event has four CSV files with a shared `event_time` axis.

## Event composition

**Figure 4. Event distribution** The dataset includes 3,027 autonomous and 2,146 manual driving events. Each event appears once in the table.

![Figure 4 Event counts by category, city, driving mode and compliance](manuscript/figures/fig4.png)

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

Rates use the corresponding road-test distances in Table 2.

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

**Figure 5. Event subtypes and driving contexts** Each event has one of [34 subtypes](statistics/scene_diversity/category_scene_counts.csv) and may have multiple [context labels](statistics/scene_diversity/special_scene_matrix_counts.csv). The outer ring shows subtypes within each category. The bars show how often each context occurs across all 5,173 events.

![Figure 5 Primary subtypes and overlapping contexts](manuscript/figures/fig5.png)

## Tracing a violation

**Figure 6. Overtaking on the right in Nanjing**

In the [sample archive](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_08_Overtake.zip), filter `*_EvidenceChain.csv` for `trigger_overtake = 1`. The 321 consecutive rows from 13.26 to 16.46 s have `OvertakeDirection = 2`. The ego vehicle passed the tracked vehicle on the right. Provision `IMR_47.4` requires overtaking on the left. The decision `com_IMR_47_4 = -1` matches the reviewed label `Violation` in `*_record.json`.

![Figure 6 Motion, lane position and evidence for the right-side overtake](manuscript/figures/fig6.png)

[Figure 6 data](statistics/technical_validation/temporal_consistency_case_source.csv) · [Cross-file checks](statistics/technical_validation/temporal_consistency_case_qa.json)

## Cross-city evaluation

The [example split](splits/) keeps all events recorded in the same city on the same day together. Use the 3,766 Nanjing events for five-fold cross-validation by recording day. Reserve all 1,407 Changchun events for the final test. Repeated visits can cover the same roads on different days.

[Event assignments](splits/cross_city_split.csv) · [Reproduction script](splits/generate_splits.py) · [Counts for each fold](splits/README.md#folds)

## Review and validation

We recorded **11,978 candidate events**. Because staff time for manual review was limited, we removed 4,000 events before offline processing and review. We reviewed the remaining **7,978 events**, excluded 2,805 and retained **5,173** (64.8% of those reviewed). Of the [303 repaired records](statistics/technical_validation/README.md#repairs-to-retained-records), 123 had a change in the final compliance label and 180 retained their original label. See the [city-level counts](statistics/technical_validation/candidate_release_repair_counts.csv) and [counting notes](statistics/technical_validation/README.md).

We plan to process and review the 4,000 events removed at the outset and add those that meet the dataset's quality criteria in future releases.

All 5,173 retained records have a driving mode, compliance label and applicable provision information. The [timing audit](statistics/technical_validation/README.md#video-validation) covered all 36,211 videos. After aligning each time axis to its first sample, 99.981% of video frames fell within the CSV time range. All 112 videos in the 16 sample archives passed a separate [full decoding check](samples/validation_summary.json).

## Code and documentation

[Processing scripts](code/) cover structured event data, evidence chains, record generation, video processing and validation. See the [code guide](CODE_AVAILABILITY.md) for dependencies and entry points.

## Citation and licence

Wang, H. & Zhao, C. (2026). *A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring*. Science Data Bank (ScienceDB). [https://doi.org/10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)

The [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence covers the dataset. Software and [third-party imagery](manuscript/README.md#basemap) are outside this licence.

## Team

TLCD was developed by the Safety Of The Intended Functionality (SOTIF) research team at the School of Vehicle and Mobility, Tsinghua University, and the Tsinghua Intelligent Vehicle Design and Safety Research Institute. We thank the contributors who supported vehicle integration, road testing, rule formalisation, data processing and manual review.
