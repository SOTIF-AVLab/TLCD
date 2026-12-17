# Cross-city evaluation with TLCD 1.0

[中文说明](#中文说明) · [Event assignments](cross_city_split.csv) · [Reproduction script](generate_splits.py)

This example keeps events recorded on the same day in the same city together. An individual manoeuvre can trigger several rules, so a random split of events can put overlapping observations into different sets. A source segment is a recording interval. It does not identify a complete trip or a geographic road section.

## Folds

Use the **3,766 events from Nanjing** to develop the model. Sort the 14 distinct recording dates in ascending order and assign whole dates to folds 1 through 5 in turn, starting again at 1 after 5. In each round, use one fold for validation and the other four for training. Each event contributes to validation once.

Reserve the **1,407 events from Changchun** (11 recording days, 1,264 autonomous and 143 manual events) for a final test after model selection. Keep this set out of training, preprocessing fits, threshold selection and validation. For each round, fit any data-dependent preprocessing on the training set alone.

Dates below use month-day format in 2024. The autonomous and manual columns count events.

| Fold | Validation dates | Train | Train autonomous | Train manual | Validation | Validation autonomous | Validation manual |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 09-10, 10-08, 10-15 | 2,577 | 984 | 1,593 | 1,189 | 779 | 410 |
| 2 | 09-25, 10-10, 10-21 | 3,249 | 1,580 | 1,669 | 517 | 183 | 334 |
| 3 | 09-27, 10-11, 10-22 | 3,137 | 1,447 | 1,690 | 629 | 316 | 313 |
| 4 | 09-29, 10-12, 10-23 | 3,003 | 1,608 | 1,395 | 763 | 155 | 608 |
| 5 | 09-30, 10-14 | 3,098 | 1,433 | 1,665 | 668 | 330 | 338 |

For example, in fold 5 the two validation dates are 30 September and 14 October. The other 12 Nanjing dates contribute 3,098 training events. The test set stays the same throughout.

All eight event categories occur in every training and validation set and in the test set. Some combinations of category and mode are absent. For instance, Changchun has no manual-driving overtaking events. Report sample sizes and results by mode and category and mark empty subsets as unavailable. Repeated drives can cover the same roads on different days, so the date groups do not guarantee geographic separation within Nanjing. Differences between cities also reflect differences in driving-mode composition.

## Match events to the CSV

`cross_city_split.csv` has one row for each released event. Use `partition` and `validation_fold` together.

| Field | Meaning |
| --- | --- |
| `event_id` | SHA-256 hex digest of the UTF-8 path of the `*_record.json` file relative to `Dataset/`, using `/` separators and no leading slash |
| `city`, `date` | Collection city and local recording date from `Location` and `Date` |
| `category` | Category directory name without the numeric prefix, for example `LaneChange` |
| `driving_mode` | `Autonomous Driving` or `Manual Driving` from `DrivingMode` |
| `partition` | `development` for Nanjing or `test` for Changchun |
| `validation_fold` | 1–5 for development events and empty for test events |

The identifier lets you match an event without listing the original filenames or precise times in the public CSV. Keep the released directory names unchanged. In a Python session started at the repository root, the following function returns the subset for any event in a chosen round.

```python
from pathlib import Path
import csv
from splits.generate_splits import event_id

root = Path("/path/to/Dataset")
with open("splits/cross_city_split.csv", encoding="utf-8", newline="") as f:
    assignments = {row["event_id"]: row for row in csv.DictReader(f)}

def subset(record_path, fold):
    if fold not in range(1, 6):
        raise ValueError("Choose a fold from 1 to 5")
    row = assignments[event_id(Path(record_path), root)]
    if row["partition"] == "test":
        return "test"
    return "validation" if int(row["validation_fold"]) == fold else "train"
```

## Reproduce and verify

Run the command from the repository root with Python 3.9 or later. It uses only the standard library. Point it to the full [ScienceDB release](https://doi.org/10.57760/sciencedb.017qa) with both `Nanjing_valid/` and `Changchun_valid/`. The 16 sample events alone are insufficient. The script reads JSON files and leaves the dataset unchanged. Choose a new output filename for each run.

```bash
python3 splits/generate_splits.py /path/to/Dataset --output reproduced.csv
```

The script checks the record and date counts, unique identifiers, source-segment membership and event timestamps. It stops if a source segment spans assignments or if two event windows within a city overlap across assignments. Overlap means a positive intersection of the start and end times in `Timestamp`. The checks passed for all 5,173 events. The script prints counts by fold, subset and driving mode. Results are deterministic and can be compared with the published CSV.

## 中文说明

这是一种可复现的跨城市评价示例。同一行程可能触发多项法规，相关事件的时间窗口也可能重叠。划分时以 `record.json` 中的 `Location` 和 `Date` 为依据，确保同一城市同一采集日的事件始终在同一集合中。源记录片段 `segment` 表示录制时间区间，不能据此确定完整行程或地理路段。

1. 南京的 3,766 个事件用于模型开发。将 14 个采集日按日期升序排列，依次循环分配到第 1 至第 5 折。每轮选取一折作为验证集，其余四折用于训练。[上表](#folds)列出了各折的验证日期和事件数。
2. 长春的 1,407 个事件全部保留用于模型选定后的最终测试，其中自动驾驶 1,264 个，人工驾驶 143 个。测试集不参与预处理参数拟合、阈值选择或模型调优。
3. 例如，选第 5 折验证时，南京 9 月 30 日和 10 月 14 日的 668 个事件用于验证，南京其余 12 天的 3,098 个事件用于训练。所有划分均通过源片段和时间窗口检查，同一城市内不同集合之间没有时间窗口重叠的事件。
4. 不同采集日仍可能覆盖相同路段。建议按驾驶模式和事件类别报告样本量及评价结果。各集合均覆盖八类事件，但部分组合没有样本，例如长春没有人工驾驶超车事件，此类组合应标为不可评价。

[划分清单](cross_city_split.csv)中的 `event_id` 由事件 JSON 相对于 `Dataset/` 的路径生成。使用正斜杠分隔目录，不含开头的 `/`，按 UTF-8 编码计算 SHA-256 十六进制摘要。`partition` 为 `development` 时，`validation_fold` 指定该事件用于验证的轮次。`partition` 为 `test` 时，折号留空。请保留原目录结构，按[复现说明](#reproduce-and-verify)运行脚本，无须读取视频。
