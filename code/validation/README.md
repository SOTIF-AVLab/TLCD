# Validation and statistics

Run these commands from the repository root.

## Check the published tables

Both commands use the Python standard library. The first checks each city's initial and released counts against the [manual review totals](../../statistics/technical_validation/README.md) and regenerates the summary. The second recalculates [video timing](../../statistics/technical_validation/README.md#video-validation) from the grouped frame counts.

```bash
python3 code/validation/stat_technical_validation.py
python3 code/validation/audit_video_timing.py --groups statistics/technical_validation/video_metadata_file_audit.csv
```

## Check the event files

Download and extract the [full dataset](https://doi.org/10.57760/sciencedb.017qa). Set `TLCD_DATASET_ROOT` to the directory containing `Changchun_valid` and `Nanjing_valid`.

```bash
python3 -m pip install -r code/validation/requirements.txt
export TLCD_DATASET_ROOT=/path/to/Dataset
python3 code/validation/stat_dataset_events.py
python3 code/validation/validate_dataset_integrity.py --video-mode skip
python3 code/validation/audit_video_timing.py --dataset-root "$TLCD_DATASET_ROOT" --output local-audit/timing.csv
```

Event-level checks write to `local-audit/` by default.

- `stat_dataset_events.py` reads the JSON records to compute [event counts](../../statistics/dataset_event_statistics.md) by city, category, provision, driving mode and compliance. It also creates the event manifest used by `stat_scene_diversity.py`. Run the latter for preliminary subtype and context assignments. The [published tables](../../statistics/scene_diversity/) include the reviewers’ final decisions.
- `validate_dataset_integrity.py` checks each record, the four CSV time axes and the presence of seven videos. With `--video-mode probe` (default) or `decode`, it also compares video duration with the record's `Timestamp` interval using a half-frame tolerance at 30 Hz. The `skip` option leaves duration checks to the next command.
- `audit_video_timing.py` reads presentation timestamps from every video, verifies the shared 100 Hz CSV time axis and counts the frames that fall within it. Choose a new output path for each run.

For per-video decoding results, use the inventory from the previous step.

```bash
python3 code/validation/validate_video_integrity.py --dataset-root "$TLCD_DATASET_ROOT" \
  --event-audit local-audit/dataset_integrity_event_audit.csv --mode decode --output-dir local-audit
```

For camera resolution and frame-count checks, see the [H.264 release checker](../video_processing/README.md#current-h264-release-checker) and the [sample decoding results](../../samples/validation_summary.json).
