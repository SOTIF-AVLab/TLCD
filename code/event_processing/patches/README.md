# Example of a speed-limit correction

A lane assignment error can give the ego vehicle the speed limit of an adjacent lane. These two scripts illustrate how reviewers can propagate a correction from the map signals to the event summary.

1. [S15](S15_correct_maxspdlim_mapinfo.py) aligns the recorded lane and speed-limit signals to the event. It writes two candidate map tables alongside `MapInfo.csv`. Scheme 1 uses the recorded lane sequence. Scheme 2 infers the lane from neighbouring lane limits.
2. [S16](S16_correct_maxspdlim_evidence_json.py) reads `*_MapInfo_correct_scheme1.csv`, updates the speed-limit threshold and compliance fields in `*_EvidenceChain.csv`, then calls [S7](../s7_record_json/s7_event_json.py) to regenerate the maximum-speed event summaries for the selected date.

## Running the example

Use a working copy of the original city-level source directory. Each date must contain `zEvent_MaxSpdlim/` with segment folders ending in `_CSV`, plus the `csv_all/` and `csv_selected/` signal exports. S16 replaces evidence and JSON files in that copy. Add `--skip-json` to update only the evidence files.

Run these commands from this directory with Python, NumPy and pandas. Set the city path and date to match the source files.

```bash
CITY=/path/to/Nanjing
DATE=20240910

python S15_correct_maxspdlim_mapinfo.py \
  --event-root "$CITY/$DATE/zEvent_MaxSpdlim" \
  --csv-all-root "$CITY/$DATE/csv_all" \
  --csv-selected-root "$CITY/$DATE/csv_selected"

python S16_correct_maxspdlim_evidence_json.py --data-root "$CITY" --date "$DATE"
```

The [repair statistics](../../../statistics/technical_validation/README.md#repairs-to-retained-records) distinguish changes to upstream signals, evidence variables and final compliance labels.
