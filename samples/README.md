# TLCD 1.0 · 16 violation examples

[ScienceDB · 5,173 events](https://doi.org/10.57760/sciencedb.017qa) · [GitHub Release](https://github.com/SOTIF-AVLab/TLCD/releases/tag/samples-v1.2) · [English field dictionary](../DatasetInfo_EN.md) · [中文字段字典](../DatasetInfo.md)

Each city contributes one reviewed violation per category. The 16 examples come from different source segments and include eight autonomous and eight manual driving events. Each ZIP contains the seven updated anonymised videos, four structured CSV files, the event JSON, camera parameters and bilingual documentation.

长春和南京的八类事件各选取一条经人工复核的违规案例。16 条事件来自不同的源片段，自动驾驶和人工驾驶各 8 条。每个压缩包包含更新打码后的七路视频、四个 CSV 文件、事件 JSON、相机参数及中英文说明。

## Download

Select a city to download a ZIP. At the listed `event_time` in `*_EvidenceChain.csv`, the trigger is `1` and the decision is `-1`. Speeds are converted from m/s to km/h.

点击城市名下载。在 `*_EvidenceChain.csv` 中定位表中时刻，可核对该条款的触发状态和违规判定。速度已由 m/s 换算为 km/h。

| Category / 类别 | ZIP | Mode / 模式 | Provision / 条款 | Time / 秒 | Evidence / 判定依据 |
| --- | --- | --- | --- | ---: | --- |
| Maximum speed 最高限速 | [Changchun 长春 · 121 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_01_MaxSpdlim.zip) | Auto 自动 | `IMR_45.1` | 4.35 | 56.91 > 50.00 km/h |
| Maximum speed 最高限速 | [Nanjing 南京 · 132 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_01_MaxSpdlim.zip) | Manual 人工 | `IMR_78.3` | 3.04 | 105.40 > 100.00 km/h |
| Minimum speed 最低限速 | [Changchun 长春 · 75 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_02_MinSpdlim.zip) | Auto 自动 | `IMR_78.6` | 4.01 | 107.74 < 110.00 km/h |
| Minimum speed 最低限速 | [Nanjing 南京 · 126 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_02_MinSpdlim.zip) | Auto 自动 | `IMR_78.4` | 5.51 | 71.30 < 80.00 km/h |
| Following distance 跟车距离 | [Changchun 长春 · 82 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_03_FollowDis.zip) | Auto 自动 | `IMR_80.1` | 1.85 | 90.48 < 100.00 m |
| Following distance 跟车距离 | [Nanjing 南京 · 121 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_03_FollowDis.zip) | Manual 人工 | `IMR_80.2` | 2.41 | 42.50 < 50.00 m |
| Lateral distance 横向间距 | [Changchun 长春 · 55 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_04_LateralDis.zip) | Auto 自动 | `OSP_8.2.1` | 2.40 | Right 右侧 1.13 < 1.50 m |
| Lateral distance 横向间距 | [Nanjing 南京 · 88 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_04_LateralDis.zip) | Manual 人工 | `OSP_8.2.1` | 2.77 | Left 左侧 1.14 < 1.50 m |
| Lane change 换道 | [Changchun 长春 · 124 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_05_LaneChange.zip) | Auto 自动 | `IMR_44.1` | 4.40 | Right 右换道 · Rear gap 后车间距 14.52 < 18.11 m |
| Lane change 换道 | [Nanjing 南京 · 113 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_05_LaneChange.zip) | Auto 自动 | `IMR_44.1` | 5.58 | Left 左换道 · Rear gap 后车间距 16.34 < 22.70 m |
| Consecutive lane changes 连续换道 | [Changchun 长春 · 194 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_06_ContinueLaneChange.zip) | Manual 人工 | `OSP_9.3.1` | 4.22 | Right twice 连续向右 · 3.23 < 5.00 s |
| Consecutive lane changes 连续换道 | [Nanjing 南京 · 218 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_06_ContinueLaneChange.zip) | Manual 人工 | `OSP_9.3.1` | 9.55 | Left twice 连续向左 · 4.72 < 5.00 s |
| Road marking 道路标线 | [Changchun 长春 · 191 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_07_RoadMarking.zip) | Manual 人工 | `TSM_4.5.2` | 4.93 | Solid line overlap 压实线 |
| Road marking 道路标线 | [Nanjing 南京 · 192 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_07_RoadMarking.zip) | Manual 人工 | `TSM_4.3.1` | 9.35 | Dashed line overlap 持续压虚线 6.36 > 6.00 s |
| Overtaking 超车 | [Changchun 长春 · 453 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Changchun_08_Overtake.zip) | Auto 自动 | `IMR_47.4` | 23.97 | Passing on the right 右侧超车 |
| Overtaking 超车 | [Nanjing 南京 · 293 MB](https://github.com/SOTIF-AVLab/TLCD/releases/download/samples-v1.2/TLCD_sample_Nanjing_08_Overtake.zip) | Manual 人工 | `IMR_47.4` | 14.86 | Passing on the right 右侧超车 · [Fig. 6](../manuscript/figures/fig6.png) |

## Checking the files

The [manifest](manifest.csv) lists the event path, driving mode, provision, trigger and decision columns, first violation time, example time and archive SHA-256. See the [validation summary](validation_summary.json) and [per-video results](video_validation.csv) for the 112 fully decoded videos.

Download [SHA256SUMS](SHA256SUMS) next to the selected ZIP and replace the filename below with your download. After extraction, run the last command in the directory containing `FILES.sha256`.

下载[校验值清单](SHA256SUMS)并与压缩包放在同一目录。将下面的文件名换成下载的压缩包，解压后在 `FILES.sha256` 所在目录核对包内文件。

```bash
archive=TLCD_sample_Nanjing_08_Overtake.zip
grep -F "  $archive" SHA256SUMS | shasum -a 256 -c -
unzip "$archive"
shasum -a 256 -c FILES.sha256
```

[Camera guide](../CAMERA_PARAMETERS.md) · [Licence and citation](../README.md#citation-and-licence)
