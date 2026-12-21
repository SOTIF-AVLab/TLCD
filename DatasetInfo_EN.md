# TLCD 1.0 field dictionary

[中文](DatasetInfo.md)

## 1. Overview

The onboard monitor evaluates traffic rules continuously and sends event triggers to the recording system. The system saves the corresponding window of buffered signals and video. Offline processing and manual review produce the following files for each event.
- **Upstream structured inputs**: EgoInfo / ObjInfo / MapInfo, containing vehicle-side input signals cropped and structured within the event window.
- **Downstream evidence-chain outputs**: EvidenceChain.csv, containing key evidence fields supporting the compliance judgement.
- **Event summary record**: record.json, summarising the event time, applicable provisions, outcome, reasons and suggestions for manual review and auditing.
- **Seven camera video streams**: the `video` folder contains multiview clips aligned to the same event window for replay and manual review. These comprise front-facing 30° and 120° views, a rear view, and left-front, left-rear, right-front and right-rear views, covering six viewing directions.

---

## 2. File and Directory Organisation

### 2.1 Files for Each Event
Each event instance contains the following files in a single directory:

- `*_EgoInfo.csv`: ego-vehicle information (upstream input).
- `*_ObjInfo.csv`: object information (upstream input).
- `*_MapInfo.csv`: map and lane-marking information (upstream input).
- `*_EvidenceChain.csv`: key evidence-chain fields (downstream output).
- `*_record.json`: readable event summary (downstream output).
- `video/video_*.mp4`: event video files, comprising seven streams covering six viewing directions.

The dataset root also contains `camera_parameters.json`, which provides the complete numerical values for seven camera parameter sets.

### 2.2 File Naming Convention
Files belonging to an event follow a common naming template (corresponding to the `*` in Section 2.1):
> `<event_type>_event_<n>_<artifact>.<ext>`

where:
- `<event_type>` identifies the event category associated with a provision or scenario, for example `lane_change` / `FollowDis` / `Overtake`.
- `<n>` is the sequential event number within the current `segment`, starting at 1 and unique within that `segment`.
- `<artifact>` identifies the file content: `EgoInfo` / `ObjInfo` / `MapInfo` / `EvidenceChain` / `record`.
- `<ext>` is the file extension, either `csv` or `json`.

A `segment` groups events from a source recording. Its directory name identifies the source and the start and end times. Each segment contains one or more `event_XX` directories.

The four CSV files share a 100 Hz time axis. The `event_time` column gives time in seconds, with a 0.01 s step.

---

# Part A: Upstream Structured Inputs (Vehicle-Side Raw Inputs)

## A1. EgoInfo (Ego-Vehicle Information)

**File:** `*_EgoInfo.csv`<br>
**Role:** upstream input (structured vehicle-side raw signals).<br>
**Content:** ego-vehicle state sequences, including position, heading and speed, cropped to the event interval.

### A1.1 Field Definitions

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| Ego_GNSS_Longitude | Ego-vehicle longitude | deg |  | 0 |
| Ego_GNSS_Latitude | Ego-vehicle latitude | deg |  | 0 |
| Ego_GNSS_Azimuth | Ego-vehicle heading | deg |  | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | Hold the previous value |

---

## A2. ObjInfo (Object Information)

**File:** `*_ObjInfo.csv`<br>
**Role:** upstream input (structured object information from onboard perception fusion).<br>
**Content:** time-series attributes of the object list, with up to 30 objects, within the event interval.

### A2.1 Table Structure
- Each row represents one frame within the event interval.
- Each column represents an attribute of an `Obj<xx>` slot, for example `Obj05_Speed`.
- The maximum number of objects is fixed at 30 (Obj01 … Obj30).
- If an object is absent, values are filled according to the missing-value rules.

### A2.2 Field Definitions
| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| Obj<xx>_Class | Object class | enum | {0:invalid, 1:car, 2:truck, 3:bike, 4:bicycle, 5:pedestrain, 6:animal, 7:uncertain vehicle, 8:general object} | 0 |
| Obj<xx>_Flagstate | Object travel direction relative to the ego vehicle | enum | {0:same direction, 1:opposite direction, 2:traverse, 3:other undefined} | 3 |
| Obj<xx>_Speed | Object scalar speed | m/s |  | 0 |
| Obj<xx>_RelativeLane | Object lane relative to the ego lane | enum | {0:unknown, 1:current_lane, 2:adjacent_lane_left, 3:adjacent_lane_right, 4:left_left_lane, 5:right_right_lane} | 0 |
| Obj<xx>_Confidence | Object confidence | / | [0, 100] | 0 |
| Obj<xx>_DistanceX | Object longitudinal coordinate in the ego-vehicle frame | m |  | 0 |
| Obj<xx>_DistanceY | Object lateral coordinate in the ego-vehicle frame | m |  | 0 |
| Obj<xx>_RelativeVx | Object longitudinal relative velocity | m/s |  | 0 |
| Obj<xx>_RelativeVy | Object lateral relative velocity | m/s |  | 0 |
| Obj<xx>_Length | Object length | m |  | 0 |
| Obj<xx>_Width | Object width | m |  | 0 |
| Obj<xx>_TrackStatus | Object track status | enum | {0:invalid, 1:new, 2:coasted, 3:update} | 0 |

### A2.3 Additional Information
- Slot numbering: an object retains the same slot while its `Obj<xx>_TrackStatus` remains valid.
- Coordinate convention: the ego-vehicle frame is right-handed, with its origin at the centre of the rear axle. The longitudinal X axis points forwards towards the front of the vehicle; the lateral Y axis points to the left.


---

## A3. MapInfo (Map and Lane-Marking Information)

**File:** `*_MapInfo.csv`<br>
**Role:** upstream input (structured map-localisation and lane-marking information).<br>
**Content:** road attributes within the event interval, including road type, curvature, slope, speed limits and lane types, together with lane-marking parameters such as Quality, polynomial coefficients C0–C3 and Type.


### A3.1 Field Definitions
| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| Road_type | Road type at the ego-vehicle location | enum | {0:unknown, 1:multiple_carriageway, 2:single_carriageway, 4:service_road, 6:ramp_entry, 7:ramp_exit, 9:jct, 18:service_area_approach, 19:service_area_jct, 20:service_area_approach_jct, 27:toll_booth, 31:motorway_entry_ramp, 32:motorway_exit_ramp, 34:tunnel, 36:inner_link_of_an_intersection, 37:toll_area, 38:rest_area, 39:auxiliary_lane} | 0 |
| Road_Curve | Road curvature at the ego-vehicle location | 1/m |  | 0 |
| Road_Slope | Road slope angle at the ego-vehicle location | rad |  | 0 |
| Lane_type_<*Lane> | Lane type | enum | {0:unknown, 1:regular_lane, 2:deceleration_lane, 3:acceleration_lane, 4:compound_lane, 5:drivable_parking_lane, 8:slow_lane, 9:drivable_shoulder_lane, 10:shoulder_lane, 12:regulated_access_lane, 13:variable_driving_lane, 14:emergency_strip, 15:other_lane} | 0 |
| LaneMaxSpdlim_<n> | Maximum speed limit of main lane n | km/h | n=1..5, numbered from left to right | 0 |
| LaneMinSpdlim_<n> | Minimum speed limit of main lane n | km/h | n=1..5, numbered from left to right | 0 |
| LaneNumSameDirection | Number of main lanes in the same direction | / |  | 0 |
| EgoLaneIndex | Index of the main lane occupied by the ego vehicle | / | 1,2,3,4,5, numbered from left to right | 0 |
| MAP_Q_<*line> | Lane-marking quality | / | [0, 1] | 0 |
| MAP_C0_<*line> | Lane-marking polynomial coefficient C0 | m |  | 0 |
| MAP_C1_<*line> | Lane-marking polynomial coefficient C1 | / |  | 0 |
| MAP_C2_<*line> | Lane-marking polynomial coefficient C2 | 1/m |  | 0 |
| MAP_C3_<*line> | Lane-marking polynomial coefficient C3 | 1/m² |  | 0 |
| MAP_Type_<*line> | Lane-marking type | enum | {0:unknown, 1:solid_line, 2:dashed_line, 3:double_solid_line, 4:double_dashed_line, 5:left_solid_right_dashed, 6:right_solid_left_dashed, 7:DiversionLine, 10:others} | 0 |

### A3.2 Additional Information
- `Lane_type_<*Lane>` covers three lanes: `<*Lane>` is `CurrentLane` for the ego lane, `LeftLane` for the lane to its left, or `RightLane` for the lane to its right.
- `LaneMaxSpdlim_<n>`, `LaneMinSpdlim_<n>`, `LaneNumSameDirection` and `EgoLaneIndex` are present in `MapInfo.csv` for every event category.
- `MAP_xx_<*line>` covers four lane markings. `<*line>` is `Left1` for the left boundary of the ego lane, `Left2` for the left boundary of the lane to its left, `Right1` for the right boundary of the ego lane, or `Right2` for the right boundary of the lane to its right.
- Lane-marking points are fitted with the cubic polynomial `y=C3*x^3 + C2*x^2 + C1*x +C0`.

---

# Part B: Evidence-Chain Outputs and Event Records

## B1. EvidenceChain (Compliance Evidence Chain)

**File:** `*_EvidenceChain.csv`<br>
**Role:** downstream output (monitoring results and extracted key evidence).<br>
**Content:** key evidence fields supporting compliance judgements and facilitating review and auditing. Evidence-chain fields are typically derived from:
- Upstream inputs (EgoInfo / ObjInfo / MapInfo).
- Key internal monitoring variables, such as TTC and distance thresholds.
- Key internal monitoring propositions, including computed propositions, trigger conditions and violation judgements.


### B1.1 Field Structure
Evidence-chain fields depend on the event category, which determines the relevant provisions, trigger logic and judgement criteria. All categories nevertheless share three components:
- `event_time`, the event-relative time axis.
- Trigger and judgement results for the relevant provisions: `trigger_*`, `com_*`.
- Key propositions or variables used to identify violations, together with the corresponding compliance thresholds.

### B1.2 Maximum-Speed-Limit Provisions

#### B1.2.1 Relevant Provisions
The dataset includes `6` maximum-speed-limit provisions. Their IDs and texts are listed below:

| Provision ID | Provision text |
|---|---|
| IMR_45.1 | A motor vehicle shall not exceed the speed indicated by speed-limit signs or road markings. |
| IMR_46.3 | A motor vehicle shall not exceed 30 km/h when negotiating a sharp bend. |
| IMR_46.4 | A motor vehicle shall not exceed 30 km/h when travelling along a narrow road or crossing a narrow bridge. |
| IMR_46.5 | A motor vehicle shall not exceed 30 km/h when descending a steep slope. |
| IMR_78.1 | On expressways, small passenger vehicles shall not exceed 120 km/h, and other motor vehicles shall not exceed 100 km/h. |
| IMR_78.3 | If a posted maximum speed limit differs from the lane-speed requirements stated above, the maximum speed indicated by the sign shall apply. |

#### B1.2.2 Field Definitions

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_IMR_45_1 | Trigger state for IMR_45.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_46_3 | Trigger state for IMR_46.3 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_46_4 | Trigger state for IMR_46.4 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_46_5 | Trigger state for IMR_46.5 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_1 | Trigger state for IMR_78.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_3 | Trigger state for IMR_78.3 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_IMR_45_1 | Compliance state for IMR_45.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_46_3 | Compliance state for IMR_46.3 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_46_4 | Compliance state for IMR_46.4 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_46_5 | Compliance state for IMR_46.5 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_1 | Compliance state for IMR_78.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_3 | Compliance state for IMR_78.3 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Road_type | Road type at the ego-vehicle location | enum | See A3.1 | 0 |
| Lane_type | Ego-lane type | enum | See A3.1 | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| IsMaxSpdsignArea | Whether the ego vehicle is within an area governed by a maximum-speed-limit sign | bool |  | 0 |
| Thres_MaxSpdlim | Maximum-speed-limit threshold | km/h |  | -1 |
| LaneNumSameDirection | Number of main lanes in the same direction | / |  | 0 |
| EgoLaneIndex | Index of the main lane occupied by the ego vehicle, numbered from left to right | / | 1,2,3,4,5 | 0 |
| LaneMaxSpdlim_<n> | Maximum speed limit of main lane n | km/h | n=1..5, numbered from left to right | 0 |

### B1.3 Minimum-Speed-Limit Provisions

#### B1.3.1 Relevant Provisions
The dataset includes `5` minimum-speed-limit provisions. Their IDs and texts are listed below:

| Provision ID | Provision text |
|---|---|
| IMR_78.2 | Vehicles travelling on expressways shall maintain a speed of at least 60 km/h. |
| IMR_78.4 | If a posted minimum speed limit differs from the lane-speed requirements stated above, the minimum speed indicated by the sign shall apply. |
| IMR_78.5 | Where there are 2 lanes in the same direction, the minimum speed in the left lane is 100 km/h. |
| IMR_78.6 | Where there are 3 or more lanes in the same direction, the minimum speed in the leftmost lane is 110 km/h. |
| IMR_78.7 | Where there are 3 or more lanes in the same direction, the minimum speed in the middle lanes is 90 km/h. |

#### B1.3.2 Field Definitions

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_IMR_78_2 | Trigger state for IMR_78.2 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_4 | Trigger state for IMR_78.4 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_5 | Trigger state for IMR_78.5 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_6 | Trigger state for IMR_78.6 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_78_7 | Trigger state for IMR_78.7 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_IMR_78_2 | Compliance state for IMR_78.2 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_4 | Compliance state for IMR_78.4 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_5 | Compliance state for IMR_78.5 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_6 | Compliance state for IMR_78.6 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_78_7 | Compliance state for IMR_78.7 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Road_type | Road type at the ego-vehicle location | enum | See A3.1 | 0 |
| Lane_type | Ego-lane type | enum | See A3.1 | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| IsMinSpdsignArea | Whether the ego vehicle is within an area governed by a minimum-speed-limit sign | bool |  | 0 |
| LaneNumSameDirection | Number of main lanes in the same direction | / |  | 0 |
| LaneMinSpdlim_<n> | Minimum speed limit of main lane n | km/h | n=1..5, numbered from left to right | 0 |
| mainLaneNum | Number of main lanes with a valid minimum speed limit (the number of fields from `LaneMinSpdlim_1` to `LaneMinSpdlim_5` whose values exceed 0) | / | {2,3,4,5} | 0 |
| EgoLaneIndex | Index of the main lane occupied by the ego vehicle, numbered from left to right | / | 1,2,3,4,5 | 0 |
| Special_case | Special circumstances for minimum-speed rules | enum | {0:none, 1:congestion, 2:construction, 3:uphill_slow_driving, 4:downhill_slow_driving, 5:curve} | 0 |
| Thres_MinSpdlim | Minimum-speed-limit threshold | km/h |  | -1 |


### B1.4 Following-Distance Provisions

#### B1.4.1 Relevant Provisions
The dataset includes `2` following-distance provisions. Their IDs and texts are listed below:

| Provision ID | Provision text |
|---|---|
| IMR_80.1 | On expressways, a motor vehicle travelling above 100 km/h shall maintain a distance of at least 100 m from the preceding vehicle in the same lane. |
| IMR_80.2 | On expressways, a motor vehicle travelling at no more than 100 km/h shall maintain a distance of at least 50 m from the preceding vehicle in the same lane. |

#### B1.4.2 Field Definitions

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_IMR_80_1 | Trigger state for IMR_80.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_IMR_80_2 | Trigger state for IMR_80.2 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_IMR_80_1 | Compliance state for IMR_80.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_80_2 | Compliance state for IMR_80.2 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| Road_type | Road type at the ego-vehicle location | enum | See A3.1 | 0 |
| Congestion | Whether traffic is congested | bool |  | 0 |
| Lane_type | Ego-lane type | enum | See A3.1 | 0 |
| Dis_FV | Distance between the ego vehicle and the preceding vehicle in the same lane | m |  | -1 |
| Thres_Dis_FV | Following-distance threshold | m |  | -1 |

### B1.5 Lateral-Distance Provisions

#### B1.5.1 Relevant Provisions
The dataset includes `1` lateral-distance provision. Its ID and text are listed below:
| Provision ID | Provision text |
|---|---|
| OSP_8.2.1 | During driving, a lateral safety distance greater than 1.5 m should be maintained from vehicles on either side. |

#### B1.5.2 Field Definitions
| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_OSP_8_2_1 | Trigger state for OSP_8.2.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_OSP_8_2_1 | Compliance state for OSP_8.2.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| Road_type | Road type at the ego-vehicle location | enum | See A3.1 | 0 |
| Lane_type | Ego-lane type | enum | See A3.1 | 0 |
| Dis_LV | Distance between the ego vehicle and the adjacent vehicle on the left | m |  | -1 |
| Dis_RV | Distance between the ego vehicle and the adjacent vehicle on the right | m |  | -1 |
| Exist_LeftLine | Presence of a left lane marking | bool |  | 0 |
| Exist_RightLine | Presence of a right lane marking | bool |  | 0 |
| Dis_centerline | Lateral offset of the ego vehicle from its lane centreline: positive to the right, negative to the left, and 0 on the centreline (the sign is opposite to the ego-frame Y-axis convention in A2.3) | m |  | None |
| Is_Lat_avoidance | Whether the ego vehicle offsets from the lane centreline to avoid an adjacent vehicle | bool |  | 0 |
| Thres_min_LatDis | Minimum lateral-distance threshold | m |  | -1 |
| Thres_Offset_centerline | Threshold for detecting an offset from the lane centreline | m |  | -1 |


### B1.6 Lane-Change Provisions
#### B1.6.1 Relevant Provisions
The dataset includes `2` lane-change provisions. Their IDs and texts are listed below:
| Provision ID | Provision text |
|---|---|
| IMR_44.1 | A motor vehicle changing lanes shall not interfere with the normal movement of motor vehicles travelling in the relevant lanes. |
| OSP_9.3.1 | When changing lanes, a vehicle should not change across two or more lanes consecutively. |


#### B1.6.2 Field Definitions for Ordinary Lane Changes

The evidence chain for an ordinary lane-change event is stored in `lane_change_event_<n>_EvidenceChain.csv` and supports the compliance judgement for `IMR_44.1`.

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_IMR_44_1 | Trigger state for IMR_44.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_IMR_44_1 | Compliance state for IMR_44.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_44_1_RVTL | Compliance state for IMR_44.1 with respect to the following vehicle in the target lane | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_44_1_FV | Compliance state for IMR_44.1 with respect to the preceding vehicle | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| RVTL_Velocity | Speed of the following vehicle in the target lane | m/s |  | -1 |
| overlap_LeftLine | Whether the ego vehicle overlaps the left lane marking | bool |  | 0 |
| overlap_RightLine | Whether the ego vehicle overlaps the right lane marking | bool |  | 0 |
| TTC_FV | Time to collision (TTC) with the preceding vehicle | s |  | -1 |
| dis_RVTL | Distance to the following vehicle in the target lane | m |  | -1 |
| Thres_TTC_FV | Minimum TTC with the preceding vehicle at lane-change onset | s |  | -1 |
| Thres_dis_RVTL | Minimum required distance to the following vehicle in the target lane during a lane change | m |  | -1 |

#### B1.6.3 Field Definitions for Consecutive Lane Changes

The evidence chain for a consecutive-lane-change event is stored in `ContinueLC_event_<n>_EvidenceChain.csv` and supports the compliance judgement for `OSP_9.3.1`.

| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_IMR_44_1 | Lane-change trigger for IMR_44.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_OSP_9_3_1 | Trigger state for OSP_9.3.1 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_OSP_9_3_1 | Compliance state for OSP_9.3.1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| overlap_LeftLine | Whether the ego vehicle overlaps the left lane marking | bool |  | 0 |
| overlap_RightLine | Whether the ego vehicle overlaps the right lane marking | bool |  | 0 |
| last_cross_time | Time of the most recent lane-marking crossing | s |  | -1 |
| last_cross_dir | Direction of the most recent lane-marking crossing | enum | {-1:right, 0:none, 1:left} | 0 |
| current_cross_dir | Direction of the current lane-marking crossing | enum | {-1:right, 0:none, 1:left} | 0 |
| Thres_LaneChangeCross_gap | Maximum interval between two lane-marking crossings for consecutive-lane-change detection | s |  | -1 |

#### B1.6.4 Additional Notes
- Event intervals for ordinary and consecutive lane changes are recorded in `lane_change_events.csv` and `ContinueLC_events.csv`, respectively, and the corresponding evidence-chain files are exported separately.
- The ordinary lane-change evidence chain contains only fields related to `IMR_44.1`. The consecutive-lane-change evidence chain contains compliance fields only for `OSP_9.3.1`; its `trigger_IMR_44_1` field represents the underlying lane-change trigger.
- `Thres_TTC_FV` is fixed at `1.8 s` in the ordinary lane-change evidence chain.
- `Thres_dis_RVTL` is calculated as `-3.4 * (Ego_velocity - RVTL_Velocity) + 13.6`. When the index of the following vehicle in the target lane is invalid, `Thres_dis_RVTL` is set to `-1`.
- `Thres_LaneChangeCross_gap` is fixed at `5 s` in the consecutive-lane-change evidence chain.

### B1.7 Road-Marking Provisions

#### B1.7.1 Relevant Provisions
The dataset includes `3` road-marking provisions. Their IDs and texts are listed below:

| Provision ID | Provision text |
|---|---|
| TSM_4_3_1 | A dashed white line permits a vehicle to cross or briefly straddle it when safe to do so. |
| TSM_4_5_2 | A solid white line indicates a carriageway edge that vehicles are prohibited from crossing. |
| TSM_4_5_3 | Channelising markings require vehicles to follow the designated route; vehicles shall not drive on or cross these markings. |


#### B1.7.2 Field Definitions
| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_TSM_4_3_1 | Trigger state for TSM_4_3_1 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_TSM_4_5_2 | Trigger state for TSM_4_5_2 | enum | {0:not-triggered, 1:trigger} | 0 |
| trigger_TSM_4_5_3 | Trigger state for TSM_4_5_3 | enum | {0:not-triggered, 1:trigger} | 0 |
| com_TSM_4_3_1 | Compliance state for TSM_4_3_1 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_TSM_4_5_2 | Compliance state for TSM_4_5_2 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_TSM_4_5_3 | Compliance state for TSM_4_5_3 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| overlap_LeftLine | Whether the ego vehicle overlaps the left lane marking | bool |  | 0 |
| overlap_RightLine | Whether the ego vehicle overlaps the right lane marking | bool |  | 0 |
| lanechange_stage | Lane-change stage | enum | {0:not-change, 1:left_lanechange_s1, 2:left_lanechange_s2, 3:right_lanechange_s1, 4:right_lanechange_s2, 5:unknown} | 0 |
| MAP_Type_Left1 | Type of the lane marking to the left of the ego vehicle | enum | See A3.1 | 0 |
| MAP_Type_Right1 | Type of the lane marking to the right of the ego vehicle | enum | See A3.1 | 0 |
| Time_ContinuousLineOverlap | Duration of continuous lane-marking overlap by the ego vehicle | s |  | 0 |
| Thres_MaxContinuousLineOverlap | Maximum permitted duration of continuous lane-marking overlap | s |  | -1 |

### B1.8 Overtaking Provisions

#### B1.8.1 Relevant Provisions
The dataset includes `4` overtaking provisions, listed below:

| Provision ID | Provision text |
|---|---|
| IMR_47.4 | A following vehicle shall overtake the preceding vehicle on its left. |
| IMR_82.5 | On expressways, motor vehicles shall not overtake on ramps, acceleration lanes or deceleration lanes. |
| TSL_43.6 | Overtaking is prohibited in tunnels. |
| TSL_43.8 | Overtaking is prohibited on urban road sections with heavy traffic. |

#### B1.8.2 Field Definitions
| Field name | Meaning | Unit | Range / enumeration | Missing-value rule |
|---|---|---|---|---|
| event_time | Time relative to the event | s |  |  |
| trigger_overtake | Whether overtaking is triggered | enum | {0:not-triggered, 1:trigger} | 0 |
| com_IMR_47_4 | Compliance state for IMR_47.4 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_IMR_82_5 | Compliance state for IMR_82.5 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_TSL_43_6 | Compliance state for TSL_43.6 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| com_TSL_43_8 | Compliance state for TSL_43.8 | enum | {0:not-triggered, 1:compliance, -1:violation} | 0 |
| Ego_velocity | Ego-vehicle speed | m/s |  | -1 |
| FV_velocity | Speed of the preceding vehicle being overtaken | m/s |  | -1 |
| FV_DistanceX | Longitudinal distance of the vehicle being overtaken relative to the ego vehicle | m |  | -1 |
| FV_DistanceY | Lateral distance of the vehicle being overtaken relative to the ego vehicle | m |  | -1 |
| FV_ObjID | Object ID of the vehicle being overtaken | id | {-1:unavailable, 1-30:object id} | -1 |
| OvertakeDirection | Overtaking direction | enum | {0:none, 1:left, 2:right} | 0 |
| Road_type | Road type at the ego-vehicle location | enum | See A3.1 | 0 |
| Lane_type | Ego-lane type | enum | See A3.1 | 0 |
| Congestion | Whether traffic is congested | bool |  | 0 |
| overlap_LeftLine | Whether the ego vehicle overlaps the left lane marking | bool |  | 0 |
| overlap_RightLine | Whether the ego vehicle overlaps the right lane marking | bool |  | 0 |
| last_cross_time | Time of the most recent lane-marking crossing | s |  | -1 |
| last_cross_dir | Direction of the most recent lane-marking crossing | enum | {-1:right, 0:none, 1:left} | 0 |
| current_cross_dir | Direction of the current lane-marking crossing | enum | {-1:right, 0:none, 1:left} | 0 |

#### B1.8.3 Additional Notes
- Overtaking evidence-chain filenames follow the pattern `Overtake_event_<n>_EvidenceChain.csv`; their field names match the table above.
- Two valid lane changes in opposite directions form an overtaking candidate if the lane-marking crossings occur less than `20 s` apart. Reviewers then check whether the ego vehicle actually passed the preceding vehicle (see B2.2).
- `trigger_overtake` records the frame-level trigger state. It is `1` during the second lane change when the tracked vehicle is behind the ego vehicle or was already behind it before tracking was lost.
- The vehicle to be overtaken is selected at the onset of the first lane change. The ego lane is identified from the left and right cubic lane-marking equations in the `MapInfo.csv` generated by S5. The nearest preceding vehicle in that lane is then selected from `ObjInfo.csv`. Subsequent frames are matched using similarity in the target state `x/y/vx`, rather than relying directly on the previous index.
- When `FV_ObjID` is valid, `FV_DistanceX < 0` indicates that the vehicle being overtaken is behind the ego vehicle. If the target is unavailable or tracking is lost, `FV_velocity`, `FV_DistanceX` and `FV_DistanceY` are set to `-1`, and `FV_ObjID` is set to `-1`.
- `OvertakeDirection` is valid only in frames where `trigger_overtake == 1`: `1` indicates overtaking on the left and `2` indicates overtaking on the right. It is `0` in all untriggered frames.


---

## B2. record.json (Readable Event Summary)

**File:** `*_record.json` (for example, `lane_change_event_1_record.json`).<br>
**Role:** downstream output (readable event-level summary / audit record).<br>
**Content:** `record.json` summarises the event time, applicable provisions, temporal anchors, key facts, compliance outcome, reasons for any violation and driving suggestions. See `EvidenceChain.csv` for the frame-level trigger states and evidence supporting the judgement.

### B2.1 Common JSON Structure
The `record.json` files for all event categories share the following top-level structure:

```json
{
  "Location": "China, Nanjing",
  "Date": "YYYY-MM-DD",
  "Time": "HH:MM:SS.xxx -- HH:MM:SS.xxx",
  "Timestamp": "xxxxxxxxxxxxx -- xxxxxxxxxxxxx",
  "DrivingMode": "Manual Driving",
  "camera_set_id": "camera_017bfd08f0c7",
  "Article": {
    "ID": "IMR_44.1",
    "Text": ["..."]
  },
  "EventAnchor": {
    "Anchor_type": "...",
    "anchor_time": "xx s"
  },
  "Evidence": {
    "Article_status": {
      "IMR_44.1": "Compliance/Violation/Unknown"
    },
    "...category-specific key evidence...": "..."
  },
  "Result": {
    "Compliance_label": "Compliance/Violation",
    "Violation_reason": "...",
    "Driving_suggestion_VLM": "...",
    "Scenario_description_VLM": "..."
  }
}
```

### B2.2 Field Definitions
| Field name | Meaning | Description |
|---|---|---|
| Location | Collection location | Set to `China, Nanjing` or `China, Changchun`, according to the collection city |
| Date | Event date | Derived from the absolute event start time |
| Time | Event start and end times | Absolute time interval in the format `HH:MM:SS.xxx -- HH:MM:SS.xxx` |
| Timestamp | Event start and end timestamps | Interval defined by 13-digit Unix timestamps in milliseconds, in the format `xxxxxxxxxxxxx -- xxxxxxxxxxxxx` |
| DrivingMode | Driving mode | Either `Manual Driving` or `Autonomous Driving` |
| camera_set_id | Camera parameter set ID | References the parameter set with the same ID in the root-level `camera_parameters.json` |
| Article.ID | Applicable provision ID(s) | Multiple provisions are joined by ` & ` |
| Article.Text | Applicable provision text | A string or list of strings corresponding to `Article.ID` |
| EventAnchor.Anchor_type | Event-anchor type | Type of extraction anchor or state transition for the event; values vary by event category |
| EventAnchor.anchor_time | Event-anchor time | A string or list of strings specifying one anchor time or a set of anchor/interval-boundary times in `s`; the meaning is determined by `Anchor_type` |
| Evidence | Summary of key facts | Fields may differ across event categories; they record readable evidence directly relevant to the rule judgement, such as crossing times, target-vehicle distances, road types and thresholds |
| Evidence.Article_status | Provision-level judgement | Records the English state `Compliance`, `Violation` or `Unknown` for each triggered provision; transitions use English state sequences joined by `→`, such as `Compliance→Violation` |
| Evidence.Overtake_behavior_confirmed | Manually reviewed event-level flag | For `08_Overtake` events, `true` indicates a completed overtake on the left (OT1) or right (OT2). `false` indicates lane changes only (OT3). |
| Evidence.Target_vehicle_passed_between_lane_changes | Automatic comparison of target positions | Compares the target’s longitudinal position relative to the ego vehicle at the start of each lane change. The ego vehicle may pass the target after the second lane change begins, so this value can be `false` even for a completed overtake. |
| Result.Compliance_label | Reviewed event-level label | `Compliance` or `Violation` in the released events |
| Result.Violation_reason | Reason for violation | Usually `None` for compliant events; if evidence is insufficient, explains why it is missing |
| Result.Driving_suggestion_VLM | Driving suggestion | An auxiliary English suggestion generated using a vision-language model and subsequently revised; it concerns the recorded event interval and supports manual review and presentation |
| Result.Scenario_description_VLM | Scene description | An English scene description generated from the corresponding videos and structured evidence, then revised; it describes roads, lanes, vehicles, distances, speeds, markings or lane-change processes relevant to the provision category |

### B2.3 Conventions
- `Result.Compliance_label` records the manually reviewed outcome for the event. Use the trigger and compliance fields in `EvidenceChain.csv` to trace the decision.
- To select the 41 completed overtakes, filter `08_Overtake` records by `Evidence.Overtake_behavior_confirmed = true`. The 11 OT3 events can be used to study how to recognise overtaking manoeuvres and determine when traffic rules apply. In these events, `Compliance` in `Result.Compliance_label` means only that no overtaking violation was recorded.
- All keys, enumerated values and text in `record.json` are in English.
- `Scenario_description_VLM` and `Driving_suggestion_VLM` are auxiliary annotations. They do not determine `Compliance_label`.
- `EventAnchor` contains `Anchor_type` and `anchor_time`. The latter is a string or list of strings identifying the times of event extraction or state transitions.
- `Evidence` summarises key facts specific to the event category.
- `camera_set_id` is a string identifying the camera parameter set for the event. The video tag selects the camera within that set.

### B2.4 Corrections during manual review

Repairs changed the compliance label in 123 of 303 records. The other 180 retained their original label. Each record appears in one row of the table.

| Records | Upstream signals | Affected variables in `EvidenceChain.csv` | `Result.Compliance_label` in `record.json` |
| ---: | --- | --- | --- |
| 63 | Corrected | Unchanged | Unchanged |
| 117 | Corrected | Updated | Unchanged |
| 123 | Corrected | Updated | Changed |

In 63 records, the corrected signals did not affect any evidence-chain variables.

The most common error was assigning the wrong speed limit after misidentifying the ego vehicle’s lane. Other errors included applying a 40 km/h limit for an upcoming ramp to the main carriageway, misclassifying lane markings and missing signs advising drivers to slow down in work zones or on ascents and descents.


# Part C: Event Video Data

## C1. video (Event Video Folder)

**Content:** seven camera clips associated with an event, supporting manual review, replay, presentation and audit traceability. They should correspond to the same event as `EgoInfo / ObjInfo / MapInfo`, `EvidenceChain.csv` and `record.json`, and share its time window.

### C1.1 Directory Structure
- Each event has its own `video` folder.
- The folder normally contains seven video files covering six viewing directions: `video_30_event_<n>`, `video_120_event_<n>`, `video_rear_event_<n>`, `video_Side_B_event_<n>`, `video_Side_F_event_<n>`, `video_Side_L_event_<n>`, `video_Side_R_event_<n>`.


### C1.2 Viewing Directions, Video Resolutions and Processing Status

The front-facing cameras provide a 30° narrow-angle view and a 120° wide-angle view. All resolutions below refer to the provided videos and are expressed as width × height in pixels.

| Video tag | Viewing direction | Video resolution | Video processing status |
|---|---|---|---|
| `30` | Front-facing 30° narrow-angle view | 1408×792 | Rectified |
| `120` | Front-facing 120° wide-angle view | 1408×792 | Distortion retained |
| `rear` | Rear view | 1920×1200 | Distortion retained |
| `Side_F` | Left-front view | 1920×1200 | Distortion retained |
| `Side_L` | Left-rear view | 1920×1200 | Distortion retained |
| `Side_R` | Right-front view | 1920×1200 | Distortion retained |
| `Side_B` | Right-rear view | 1920×1200 | Distortion retained |

Video processing status follows the usage convention adopted for this dataset: the front-facing 30° videos are treated as rectified, while the other six streams retain distortion.

### C1.3 Time alignment and use

The videos run at 30 frames per second and the CSV files contain 100 samples per second. Subtract the first presentation timestamp from the video timestamps and the first `event_time` value from the CSV times. Within their shared interval, match each frame to the nearest CSV sample.

Use the seven views in `video/` to replay the event. Read the reviewed event label from `Result.Compliance_label` in `record.json` and the trigger states, judgements and associated measurements at each time step from `EvidenceChain.csv`.

## C2. Camera Parameters

**File:** [camera_parameters.json](camera_parameters.json) in the dataset root. It contains the following seven parameter sets, each providing complete numerical parameters for seven cameras.

### C2.1 Parameter Sets

| Parameter set | camera_set_id |
|---|---|
| Vehicle 22 · Set 1 | `camera_017bfd08f0c7` |
| Vehicle 22 · Set 2 | `camera_8613fcc9f76c` |
| Vehicle 27 | `camera_921a87bc52d9` |
| Vehicle 28 | `camera_98a4ec8935ef` |
| Vehicle 31 | `camera_d207758e4ce3` |
| PP16 | `camera_c5816f8fa3c8` |
| OTT73 | `camera_2f758d838450` |

### C2.2 Parameter Fields

Within `camera_sets`, each set contains a `cameras` collection with seven cameras, identified by `video_tag`. All intrinsics correspond to the final video resolution specified by `image_size`.

| Field | Meaning and unit |
|---|---|
| `video_tag` | Video tag: `30`, `120`, `rear`, `Side_F`, `Side_L`, `Side_R`, `Side_B` |
| `image_size` | Video dimensions `[width, height]`, in px |
| `camera_intrinsic_video` | Video intrinsic matrix K, of size 3×3; focal lengths and principal-point coordinates are in px |
| `distortion_coefficients_video` | Dimensionless video distortion coefficients D, ordered as `[k1, k2, p1, p2, k3, k4, k5, k6]` |
| `rotation_camera_to_ego` | 3×3 rotation matrix R from the camera frame to the ego-vehicle frame |
| `translation_camera_to_ego` | Camera-centre position `[tx, ty, tz]` in the ego-vehicle frame, in m |
| `rotation_quaternion_xyzw` | Quaternion equivalent to R, with the fixed ordering `[x, y, z, w]` |
| `T_camera_to_ego` | 4×4 homogeneous transformation matrix from the camera frame to the ego-vehicle frame |
| `T_ego_to_camera` | 4×4 inverse transformation matrix from the ego-vehicle frame to the camera frame |
| `video_projection_model` | `pinhole_rectified`: rectified pinhole model; `opencv_rational_8`: OpenCV eight-parameter rational distortion model |
| `video_processing_status` | `rectified`: rectified; `residual_distortion`: distortion retained |
| `camera_intrinsic_video_status` | Status and applicability conditions of the adopted intrinsics; read together with the usage notes in this section |

The intrinsic matrix is `K = [[fx, 0, cx], [0, fy, cy], [0, 0, 1]]`. Here, `fx` and `fy` are focal lengths in pixels, and `cx` and `cy` are principal-point coordinates.

### C2.3 Coordinate Frames and Extrinsic Transform Direction

The camera frame originates at the optical centre, with X pointing right in the image, Y downwards and Z forwards along the optical axis. The ego-vehicle frame originates at the ground projection of the rear-axle centre, with X pointing forwards, Y to the left and Z upwards.

Column vectors are used, with the extrinsic transformation `p_ego = R × p_camera + t`. To project a 3D point from the ego-vehicle frame into an image, first transform it to camera coordinates using `T_ego_to_camera`. Then apply K and D for the corresponding video. Quaternion components are ordered x, y, z, w.

### C2.4 Video Parameter Usage Notes

- **Front-facing 30° view:** treat the images as rectified. The provided K is adopted as the effective intrinsic matrix for the 1408×792 video, and D contains eight zeros. Use pinhole projection without applying undistortion again. This is the usage convention adopted for this dataset.
- **Front-facing 120° view:** K and the eight-parameter D are provided for the 1408×792 video. K assumes proportional resizing of the full image without additional cropping or reprojection; `camera_intrinsic_video_status` is marked as `conditional_full_frame_resize`.
- **Rear and four side views:** K and the eight-parameter D are provided for the 1920×1200 videos, which should be treated as retaining distortion.
- After further resizing, cropping or undistortion, use output intrinsics that match the resulting images. Distortion coefficients do not scale proportionally with a simple change in pixel dimensions.

In the OpenCV eight-parameter model, `k1` to `k6` are radial distortion coefficients, and `p1` and `p2` are tangential distortion coefficients. See the [official OpenCV documentation](https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html) for their definitions.
