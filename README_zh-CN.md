# TLCD 1.0

**面向自动驾驶交通法规合规性研究的真实道路驾驶事件数据集**

[English](README.md) · [数据说明](DATASET_INFO.md) · [中文字段字典](DatasetInfo.md) · [相机参数](CAMERA_PARAMETERS.md) · [代码](code/) · [统计结果](statistics/) · [论文图表](manuscript/)

**[前往 ScienceDB 获取全量数据 · 10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)** &nbsp; | &nbsp; **[在 GitHub 下载 16 个典型违规样例](samples/README.md#download)**

一项交通法规何时适用？哪些证据支持车辆行为的合规判定？TLCD 1.0 将经人工复核的驾驶事件与适用条款、逐帧触发状态、变量取值和阈值关联起来。研究者可以结合七路视频以及自车、周围车辆和道路信息，在同一时间窗口内复核判定过程。

数据集包含 **5,173 条事件**，覆盖 **8 类事件、17 项法规条款**。其中南京 3,766 条，长春 1,407 条。

## 如何使用

下载[南京右侧超车样例](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_08_Overtake.zip)，可按图 6 复核合规判定。[样例下载表](samples/README.md#download)按城市和事件类别列出 16 个违规案例，并标明对应条款和可查看的时刻。

## 道路测试与事件记录

**图 1　数据采集平台与事件触发记录**

子图 **a** 展示一汽红旗 EH7 研发车上 7 个摄像头、3 个激光雷达和 5 个毫米波雷达的布置。子图 **b** 展示后备厢内的硬件和数据流。树莓派以 100 Hz 运行合规性监测程序，规则触发后，工控机从缓存中保存相应时段的车辆信号和视频。

![图 1 传感器布置、记录设备及数据流](manuscript/figures/fig1.png)

**表 2　TLCD 1.0 道路测试里程与时长**　[下载 CSV](statistics/table2_road_tests.csv)

| 采集城市 | 人工驾驶 (km) | 自动驾驶 (km) | 总里程 (km) | 人工驾驶 (h) | 自动驾驶 (h) | 总时长 (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 南京 | 776.33 | 573.81 | 1,350.14 | 11.34 | 8.36 | 19.70 |
| 长春 | 51.01 | 633.79 | 684.80 | 1.73 | 7.98 | 9.71 |
| **合计** | **827.34** | **1,207.60** | **2,034.94** | **13.07** | **16.34** | **29.41** |

**图 2　道路测试路线**　南京（左）和长春（右）的测试路线覆盖高速公路和城市快速路，红点表示局部坐标原点。

![图 2 南京和长春道路测试路线](manuscript/figures/fig2.png)

**图 3　从规则触发到人工复核**　离线处理将视频、车辆运动状态、道路信息与规则判定变量和阈值对齐。复核人员结合这些记录确认最终标签。

![图 3 在线监测、事件记录与复核流程](manuscript/figures/fig3.png)

## 一条事件包含哪些文件

**表 5　数据集目录结构与文件内容**

```text
Dataset/
├── DatasetInfo.md
├── DatasetInfo_CN.md
├── camera_parameters.json
└── <Changchun_valid 或 Nanjing_valid>/
    └── <事件类别>/
        └── <源数据片段>/
            └── event_XX/
                ├── *_EgoInfo.csv
                ├── *_ObjInfo.csv
                ├── *_MapInfo.csv
                ├── *_EvidenceChain.csv
                ├── *_record.json
                └── video/
                    └── video_*.mp4
```

| 文件 | 记录方式 | 内容 |
| --- | --- | --- |
| [`DatasetInfo.md`](DatasetInfo_EN.md)、[`DatasetInfo_CN.md`](DatasetInfo.md) | 数据集共用 | 各文件的字段定义和法规条款编号 |
| [`camera_parameters.json`](camera_parameters.json) | 按相机参数组查询 | 相机内参、畸变系数和外参，通过 `camera_set_id` 选择 |
| `*_EgoInfo.csv` | 100 Hz | 自车位置、航向和速度 |
| `*_ObjInfo.csv` | 100 Hz | 最多 30 个融合目标的属性和运动状态 |
| `*_MapInfo.csv` | 100 Hz | 道路、车道、限速及车道线信息 |
| `*_EvidenceChain.csv` | 100 Hz | 规则触发状态、合规状态、阈值及关键判定变量 |
| `*_record.json` | 每条事件一份 | 事件元数据、驾驶模式、适用条款、经复核的合规标签和 VLM 辅助文本 |
| `video/video_*.mp4` | 30 Hz | 覆盖 6 个观察方向的 7 路 H.264/AVC 视频 |

用 `camera_set_id` 和视频标签查找[相机参数](CAMERA_PARAMETERS.md)。同一事件的四个 CSV 文件共用 `event_time` 时间轴。

## 事件构成

**图 4　事件分布**　自动驾驶事件 3,027 条，人工驾驶事件 2,146 条。下表中每条事件只计一次。

![图 4 事件类别、城市、驾驶模式和合规结果分布](manuscript/figures/fig4.png)

| 事件类别 | 总数 | 合规 | 违规 |
| --- | ---: | ---: | ---: |
| 最高限速 | 1,314 | 562 | 752 |
| 最低限速 | 408 | 295 | 113 |
| 跟车距离 | 581 | 69 | 512 |
| 横向距离 | 1,263 | 1,211 | 52 |
| 换道 | 806 | 703 | 103 |
| 连续换道 | 97 | 74 | 23 |
| 道路标线合规 | 652 | 509 | 143 |
| 超车 | 52 | 34 | 18 |
| **合计** | **5,173** | **3,457** | **1,716** |

**每百公里发布事件数**　[下载 CSV](statistics/05_released_events_per_100km.csv)

各列按表 2 中相应的道路测试里程换算。

| 事件类别 | 南京 | 长春 | 自动驾驶 | 人工驾驶 | 总体 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 最高限速 | 74.44 | 45.12 | 25.84 | 121.11 | 64.57 |
| 最低限速 | 14.00 | 31.98 | 27.00 | 9.91 | 20.05 |
| 跟车距离 | 29.26 | 27.16 | 39.58 | 12.45 | 28.55 |
| 横向距离 | 74.14 | 38.26 | 74.78 | 43.51 | 62.07 |
| 换道 | 43.48 | 31.98 | 45.13 | 31.55 | 39.61 |
| 连续换道 | 5.70 | 2.92 | 3.56 | 6.53 | 4.77 |
| 道路标线合规 | 35.03 | 26.14 | 33.21 | 30.34 | 32.04 |
| 超车 | 2.89 | 1.90 | 1.57 | 3.99 | 2.56 |
| **合计** | **278.93** | **205.46** | **250.66** | **259.39** | **254.21** |

**图 5　事件子类型与情景标签**　每条事件对应 [34 种子类型](statistics/scene_diversity/category_scene_counts.csv)中的一种，可具有多个[情景标签](statistics/scene_diversity/special_scene_matrix_counts.csv)。外环表示各类别下的子类型分布，左侧柱状图表示各情景标签在全部 5,173 条事件中的分布。

![图 5 事件子类型和情景标签分布](manuscript/figures/fig5.png)

## 复核一次违规判定

**图 6　南京右侧超车事件**

在[样例包](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_08_Overtake.zip)的 `*_EvidenceChain.csv` 中筛选 `trigger_overtake = 1`，可得到 13.26 至 16.46 秒的 321 个连续采样点。其间 `OvertakeDirection = 2`，表明自车从右侧超越了最初跟踪的前车。条款 `IMR_47.4` 要求从左侧超车。`com_IMR_47_4 = -1` 表示违规，与 `*_record.json` 中人工复核的 `Violation` 一致。

![图 6 超车过程中的运动状态、车道位置及判定依据](manuscript/figures/fig6.png)

[图 6 绘图数据](statistics/technical_validation/temporal_consistency_case_source.csv) · [跨文件核对结果](statistics/technical_validation/temporal_consistency_case_qa.json)

## 跨城市评价

[划分示例](splits/README.md#中文说明)将同一城市同一采集日的全部事件划入同一集合。南京的 3,766 个事件按采集日分组，用于五折交叉验证。长春的 1,407 个事件全部保留用于最终测试。不同采集日仍可能覆盖相同路段。

[逐事件划分清单](splits/cross_city_split.csv) · [生成脚本](splits/generate_splits.py) · [各折统计](splits/README.md#folds)

## 人工复核与数据核验

道路测试共记录 **11,978 条候选事件**。受人力限制，我们在离线处理和人工复核前移除了 4,000 条事件。其余 **7,978 条事件**进入人工复核，复核后排除 2,805 条，保留 **5,173 条**，占复核总数的 64.8%。在[修复后保留的 303 条记录](statistics/technical_validation/README.md#repairs-to-retained-records)中，123 条修改了合规标签，180 条合规标签不变。详见[分城市统计表](statistics/technical_validation/candidate_release_repair_counts.csv)和[统计口径说明](statistics/technical_validation/README.md)。

我们计划重新整理并逐条复核此前移除的 4,000 条事件，将符合数据质量要求的事件补入后续版本。

全部 5,173 条保留事件均包含驾驶模式、合规标签和适用条款信息。[时间核查](statistics/technical_validation/README.md#video-validation)覆盖全部 36,211 段视频。将视频首帧和 CSV 首个采样点分别归零后，99.981% 的视频帧位于 CSV 的时间范围内。另对 16 个示例包中的 112 段视频进行了[完整解码检查](samples/validation_summary.json)，全部通过。

## 代码和文档

[处理代码](code/)涵盖结构化数据提取、证据链构建、事件摘要生成、视频处理和数据核验。运行环境和入口见[代码说明](CODE_AVAILABILITY.md)。

## 引用与许可

Wang, H. & Zhao, C. (2026). *A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring*. Science Data Bank (ScienceDB). [https://doi.org/10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)

数据集采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可，该许可范围不包括软件及[第三方底图](manuscript/README.md#basemap)。

## 团队

TLCD 由清华大学车辆与运载学院、清华大学智能汽车设计与安全研究院的预期功能安全（SOTIF）研究团队构建。感谢参与车辆集成、道路测试、法规形式化、数据处理和人工复核的所有成员。
