# TLCD 1.0

**面向自动驾驶交通法规合规性研究的真实道路驾驶事件数据集**

[English](README.md) · [数据说明](DATASET_INFO.md) · [中文字段字典](DatasetInfo.md) · [相机参数](CAMERA_PARAMETERS.md) · [代码](code/) · [统计结果](statistics/) · [论文材料](manuscript/)

**[前往 ScienceDB 获取全量数据 · 10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)** &nbsp; | &nbsp; **[在 GitHub 下载 16 个代表性示例](samples/README.md#download)**

一项交通法规何时适用？哪些证据支持车辆行为的合规判定？TLCD 1.0 将经人工复核的驾驶事件与适用条款、逐帧触发状态、变量取值和阈值关联起来。研究者可以结合七路视频以及自车、周围车辆和道路信息，在同一时间窗口内复核判定过程。

数据集包含 **5,173 条事件**，覆盖 **8 类事件、17 项法规条款**。其中南京 3,766 条，长春 1,407 条。

## 如何使用

- **查看一条事件**。下载[长春换道示例](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.1/TLCD_sample_Changchun_05_LaneChange.zip)，在 `*_record.json` 中查看驾驶模式 `DrivingMode` 和最终合规结论 `Result.Compliance_label`。在 `*_EvidenceChain.csv` 中定位规则触发时刻，再按 `event_time` 对齐四个 CSV 文件，查看当时的车辆运动状态和道路条件。
- **对比不同事件**。南京和长春的 8 类事件各选取 1 条，共 16 条。每个压缩包均包含七路视频、结构化数据、相机参数和文档。[示例说明](samples/README.md)提供文件清单、校验值和核验结果。
- **获取全量数据**。通过 [ScienceDB DOI](https://doi.org/10.57760/sciencedb.017qa) 访问完整数据集和版本信息。克隆本仓库可获取文档、处理代码和汇总统计，示例压缩包另存于 GitHub Releases。

## 道路测试与事件记录

一汽红旗 EH7 研发车搭载 7 个摄像头、3 个激光雷达、5 个毫米波雷达、卫星与惯性组合导航系统及车载计算单元。数据集提供融合目标的运动状态和车辆接口输出的道路、车道信息。发布文件不含原始激光雷达、毫米波雷达、卫星与惯性导航测量数据及连续全程视频。

![图 1 红旗 EH7 研发车及传感器布置](manuscript/figures/fig1.png)

**表 2　TLCD 1.0 道路测试里程与时长**　[下载 CSV](statistics/table2_road_tests.csv)

| 采集城市 | 人工驾驶 (km) | 自动驾驶 (km) | 总里程 (km) | 人工驾驶 (h) | 自动驾驶 (h) | 总时长 (h) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 南京 | 776.33 | 573.81 | 1,350.14 | 11.34 | 8.36 | 19.70 |
| 长春 | 51.01 | 633.79 | 684.80 | 1.73 | 7.98 | 9.71 |
| **合计** | **827.34** | **1,207.60** | **2,034.94** | **13.07** | **16.34** | **29.41** |

表中里程和时长覆盖两座城市的[完整道路测试行程](DATASET_INFO.md#collection-boundary)，包括发布事件窗口以外的行驶路段。

**图 3　道路测试的空间覆盖范围**。南京（左）与长春（右）的测试路线覆盖高速公路和城市快速路，红点表示绘图采用的局部坐标原点。

![图 3 南京和长春测试路线的空间分布](manuscript/figures/fig3.png)

*图 3 底图仅用于路线展示。底图来源为 [Sentinel-2 cloudless](https://s2maps.eu) by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2024)。*

**图 4　从规则触发到人工复核**。树莓派以 100 Hz 运行交通法规合规性监测程序。规则触发后，工控机从滚动缓存中回取触发前的数据，并根据事件类别保留触发后相应时段的数据。复核人员结合结构化信号、证据链和视频确认最终标签。视觉语言模型（VLM）生成的场景描述和驾驶建议仅作辅助说明。

![图 4 在线监测、事件记录、离线处理和人工复核流程](manuscript/figures/fig4.png)

## 一条事件包含哪些文件

**表 5　数据集目录结构与文件内容**。全量数据按采集城市、事件类别、源数据片段和单个事件逐级组织。源数据片段的目录名包含来源标识和片段起止时间。8 个类别目录从 `01_MaxSpdlim` 到 `08_Overtake`。

```text
Dataset/
├── DatasetInfo.md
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
| [`DatasetInfo.md`](DatasetInfo.md) | 数据集共用 | 各文件的字段定义和法规条款编号 |
| [`camera_parameters.json`](camera_parameters.json) | 按相机参数组查询 | 相机内参、畸变系数和外参，通过 `camera_set_id` 选择 |
| `*_EgoInfo.csv` | 100 Hz | 自车位置、航向和速度 |
| `*_ObjInfo.csv` | 100 Hz | 最多 30 个融合目标的属性和运动状态 |
| `*_MapInfo.csv` | 100 Hz | 道路、车道、限速及车道线信息 |
| `*_EvidenceChain.csv` | 100 Hz | 规则触发状态、合规状态、阈值及关键判定变量 |
| `*_record.json` | 每条事件一份 | 事件元数据、驾驶模式、适用条款、经复核的合规标签和 VLM 辅助文本 |
| `video/video_*.mp4` | 30 Hz | 覆盖 6 个观察方向的 7 路 H.264/AVC 视频 |

使用视频时，按事件的 `camera_set_id` 和视频标签查找[相机参数](CAMERA_PARAMETERS.md)。四个 CSV 文件共用以秒为单位的相对时间轴 `event_time`。视频和结构化数据的采样频率不同，可按事件内相对时间关联。

## 事件构成

**图 5　5,173 条保留事件的分布**。自动驾驶事件 3,027 条，人工驾驶事件 2,146 条。下表按事件计数，每条事件只计一次。一条事件可能涉及多项法规条款，因此[条款级统计](statistics/01_city_article.csv)共包含 5,470 个事件与条款的对应关系。

![图 5 事件的城市、类别、驾驶模式和合规结果分布](manuscript/figures/fig5.png)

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

每条发布事件计一次。各列按表 2 中相应的道路测试总里程换算。按城市统计时合并两种驾驶模式，按驾驶模式统计时合并两座城市。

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

例如，南京的 3,766 条发布事件对应 1,350.14 km 的道路测试里程，平均每百公里 278.93 条。合计行按原始事件数和里程直接计算，可能与各类别四舍五入后的数值之和略有差异。[查看计算方法和原始计数](statistics/README.md#released-events-per-100-km)。

**图 6　事件子类型与情景标签**。内环表示 8 类事件各占全量数据的比例，外环展示各类别下的 [34 种主子类型](statistics/scene_diversity/category_scene_counts.csv)。每条事件只归入一种主子类型，右侧占比以所属类别的事件数为分母。例如，806 条换道事件中，364 条完成向左换道，356 条完成向右换道，86 条压线但未完成换道。

左侧柱状图展示各[情景标签](statistics/scene_diversity/special_scene_matrix_counts.csv)的事件数及其占全部 5,173 条事件的比例。同一事件可具有多个情景标签，也可没有情景标签。复核人员先归纳类别，再逐条对照结构化信号、证据链和视频，核对脚本初分结果并确认最终标签。

![图 6 事件类别、主子类型和可重叠情景标签的分布](manuscript/figures/fig6.png)

## 跨城市评价

[划分示例](splits/README.md#中文说明)将同一城市同一采集日的全部事件划入同一集合。南京的 3,766 个事件按采集日分组，用于五折交叉验证。长春的 1,407 个事件全部保留用于最终测试。不同采集日仍可能覆盖相同路段。

[逐事件划分清单](splits/cross_city_split.csv) · [生成脚本](splits/generate_splits.py) · [各折统计](splits/README.md#folds)

## 人工复核与数据核验

道路测试共记录 **11,978 条候选事件**。受人力限制，我们在离线处理和人工复核前移除了 4,000 条事件。其余 **7,978 条事件**进入人工复核，复核后排除 2,805 条，保留 **5,173 条**，占复核总数的 64.8%。在[修复后保留的 303 条记录](statistics/technical_validation/README.md#repairs-to-retained-records)中，123 条修改了合规标签，180 条合规标签不变。详见[分城市统计表](statistics/technical_validation/candidate_release_repair_counts.csv)和[统计口径说明](statistics/technical_validation/README.md)。

**后续扩充计划**。我们计划重新整理并逐条复核此前移除的 4,000 条事件，将符合数据质量要求的事件补入后续版本。

全部 5,173 条保留事件均包含驾驶模式、合规标签和适用条款信息。[时间核查](statistics/technical_validation/README.md#video-validation)覆盖全部 36,211 段视频。将视频首帧和 CSV 首个采样点分别归零后，99.981% 的视频帧位于 CSV 的时间范围内。另对 16 个示例包中的 112 段视频进行了[完整解码检查](samples/validation_summary.json)，全部通过。

## 代码和文档

[处理代码](code/)从事件级观测数据开始。S5 生成自车、目标和地图文件，S6 构建证据链，S7 生成事件记录。[历史修正程序](code/event_processing/patches/)单独列出。运行环境、视频处理、VLM 辅助复核及代码覆盖范围见[代码说明](CODE_AVAILABILITY.md)。

```bash
git clone https://github.com/SOTIF-AVLab/TLCD.git
cd TLCD
python3 code/validation/stat_technical_validation.py
```

以上命令根据[保留事件统计](statistics/01_city_category.csv)核对论文中的分城市数量并重新生成复核汇总表，无需下载视频。

## 引用与许可

Wang, H. & Zhao, C. (2026). *A traffic-law compliance dataset for autonomous vehicles based on legal driving-behaviour monitoring*. Science Data Bank (ScienceDB). [https://doi.org/10.57760/sciencedb.017qa](https://doi.org/10.57760/sciencedb.017qa)

数据集采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。使用时请核对 ScienceDB 中的相应版本。数据许可不涵盖仓库软件或第三方底图。使用示例时，请记录发布标签和压缩包校验值。

## 团队

TLCD 由清华大学车辆与运载学院、清华大学智能汽车设计与安全研究院的预期功能安全（SOTIF）研究团队构建。感谢参与车辆集成、道路测试、法规形式化、数据处理和人工复核的所有成员。
