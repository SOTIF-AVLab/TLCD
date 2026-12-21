# TLCD 1.0 dataset information

[Full dataset on ScienceDB](https://doi.org/10.57760/sciencedb.017qa) · [Sample events](samples/README.md) · [Review statistics](statistics/technical_validation/README.md)

## Scope

TLCD 1.0 links 5,173 reviewed events to seven camera views, vehicle and road signals, rule triggers and compliance decisions.

See the field definitions in [English](DatasetInfo_EN.md) or [Chinese](DatasetInfo.md) and the [camera guide](CAMERA_PARAMETERS.md).

## Collection boundary

- Locations: highways and urban expressways in Nanjing and Changchun, China.
- Collection period: 27 August–22 October 2024 in Changchun and 10 September–23 October 2024 in Nanjing.
- Total distance and duration across both cities and driving modes: 2,034.94 km and 29.41 h.
- Vehicle platform: FAW Hongqi EH7 engineering prototype with a Level 3 automated driving system.
- Included observations: seven camera streams covering six directions, structured ego-vehicle states, up to 30 fused surrounding objects, and lane-level map information.
- Excluded raw sensors: raw LiDAR, raw millimeter-wave radar, and raw GNSS/INS measurements.

The [road-test distances and durations](statistics/table2_road_tests.csv) cover the complete test drives, including travel between recorded events.

| Collection site | Manual (km) | Autonomous (km) | Total (km) | Manual (h) | Autonomous (h) | Total (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nanjing | 776.33 | 573.81 | 1,350.14 | 11.34 | 8.36 | 19.70 |
| Changchun | 51.01 | 633.79 | 684.80 | 1.73 | 7.98 | 9.71 |
| Total | 827.34 | 1,207.60 | 2,034.94 | 13.07 | 16.34 | 29.41 |

## Directory layout

```text
Dataset/
├── DatasetInfo.md
├── camera_parameters.json
├── Changchun_valid/
│   ├── 01_MaxSpdlim/
│   ├── 02_MinSpdlim/
│   ├── 03_FollowDis/
│   ├── 04_LateralDis/
│   ├── 05_LaneChange/
│   ├── 06_ContinueLaneChange/
│   ├── 07_RoadMarking/
│   └── 08_Overtake/
└── Nanjing_valid/
    └── ... same eight categories ...
```

Each source segment contains one or more `event_XX` directories. Each event has the following files.

| File | Purpose |
| --- | --- |
| `*_EgoInfo.csv` | Ego-vehicle state time series resampled to a 0.01-s grid. |
| `*_ObjInfo.csv` | Time-aligned fused-object states for surrounding traffic participants. |
| `*_MapInfo.csv` | Time-aligned road, lane, and map attributes used by the monitor. |
| `*_EvidenceChain.csv` | Category-specific trigger variables, thresholds, intermediate states, and compliance evidence. |
| `*_record.json` | Event metadata, driving mode, applicable provisions, temporal anchors, key evidence, reviewed compliance label, and auxiliary text. |
| `video/*.mp4` | Seven fixed-30-Hz H.264/AVC event videos covering 30° and 120° front views, rear, left-front, left-rear, right-front, and right-rear views. |

The seven filenames are `video_30_event_NNN.mp4`, `video_120_event_NNN.mp4`, `video_rear_event_NNN.mp4`, and `video_Side_{B,F,L,R}_event_NNN.mp4`, where `NNN` is the zero-padded event number.

## Camera parameters

Each record's top-level `camera_set_id` selects one of seven entries in `camera_parameters.json` → `camera_sets`. Within that set, match the video's tag to `cameras[].video_tag`. Every set contains seven views; the two front views have a video resolution of 1408 × 792, and the remaining five views have a resolution of 1920 × 1200.

The file includes K, eight distortion coefficients, camera-to-ego rotation and translation, an xyzw quaternion, and both directions of the 4 × 4 transform. Intrinsics correspond to the distributed video resolution. Front 30° uses effective rectified intrinsics and zero distortion under the dataset's adopted convention; front 120° intrinsics are conditional on full-frame proportional resizing without extra cropping or reprojection. See the [usage guide](CAMERA_PARAMETERS.md) for coordinate axes, units, filename mappings and an executable lookup example.

## Event labels

The top-level `DrivingMode` field in `*_record.json` stores one value per event, either `Autonomous Driving` or `Manual Driving`. The retained records include 3,027 autonomous and 2,146 manual driving events.

`Result.Compliance_label` records the reviewed event outcome, `Compliance` or `Violation`. Use `Article.ID` to identify the provisions and `*_EvidenceChain.csv` to examine when the rules were triggered and how the decisions changed.

In `08_Overtake`, pairs of lane changes in opposite directions identify candidate events. Filter for `Evidence.Overtake_behavior_confirmed = true` to select the 41 manually confirmed overtakes. The remaining 11 events (OT3) contain lane changes without a completed overtake and support studies of rule applicability.

`Result.Scenario_description_VLM` and `Result.Driving_suggestion_VLM` are auxiliary annotations. Reviewers determined the final label from the event evidence.

## Time alignment

The structured records share a 100 Hz time axis. At each step the latest available sample is carried forward. Each video uses a 30 Hz playback grid. To match a frame to a CSV row, subtract the first presentation timestamp from the video timestamps and the first `event_time` from the CSV times. Select the nearest row within the common time range.

The [timing audit](statistics/technical_validation/README.md#video-validation) reports the coverage and time differences for all 36,211 videos.

## Field dictionary notes

Provision IDs retain their punctuation in `Article.ID`. In the CSV column names, underscores replace full stops. For example, `IMR_78.2` uses `trigger_IMR_78_2` and `com_IMR_78_2`. The [field dictionary](DatasetInfo_EN.md) also lists units, missing values and reserved fields.

## Event-window construction

The monitor records event windows according to the rule being evaluated. For example, a change in compliance can anchor a following-distance event. For overtaking, two lane changes with opposite crossing directions and crossing times less than 20 s apart define the candidate window. Reviewers then check whether the ego vehicle passed the tracked vehicle.

## Recommended use

- Keep events from the same city and recording date together to reduce temporal leakage. Events from different source segments can overlap in time. The [cross-city example](splits/) groups Nanjing events into five folds by day and holds out all Changchun events for testing.
- Report sample sizes and performance by driving mode and event category. For each split, describe the city, driving-mode, category and compliance distributions. Different recording days may cover the same roads.
- Account for pronounced class imbalance and long-tailed contextual attributes.
- Treat VLM text as auxiliary annotation and verify it against the evidence chain/video for safety-critical analyses.
- Cite the exact dataset version or commit used.

## Review counts

Of 11,978 recorded candidates, 4,000 were removed before processing because staff time for manual review was limited. Reviewers examined the remaining 7,978 events, excluded 2,805 and retained 5,173. Of the [303 repaired records](statistics/technical_validation/README.md#repairs-to-retained-records), 123 had a change in `Result.Compliance_label`. See the [city-level counts and review procedure](statistics/technical_validation/README.md).

See the [event counts by category](statistics/01_city_category.csv) and [distribution by city, driving mode and compliance](statistics/).

## Samples and access

The [16 violation examples](samples/README.md#download) include one event from each city and category. Access all 5,173 events through [ScienceDB](https://doi.org/10.57760/sciencedb.017qa).
