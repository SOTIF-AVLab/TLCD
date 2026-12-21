# Validation and statistics

- `stat_dataset_events.py`: reproduce city, category, provision, driving-mode, and compliance counts.
- `stat_scene_diversity.py`: assign preliminary scene labels. The [final tables](../../statistics/scene_diversity/) include manual decisions.
- `stat_technical_validation.py` checks [city-level counts](../../statistics/technical_validation/README.md) against the reported review totals and the release inventory. The optional `--others-root` argument regenerates the initial counts from the original processing files.
- `validate_dataset_integrity.py`: validate the event directory structure, required files, JSON fields, and temporal consistency.
- `validate_video_integrity.py` checks metadata or decoding against the event window in the record JSON. It reads event paths from an inventory and writes per-file results to a separate output directory.
- `audit_video_timing.py` checks the 30 Hz presentation timestamps and the four CSV time axes. It can also recompute the aggregate results from the [published groups](../../statistics/technical_validation/video_metadata_file_audit.csv) using only the Python standard library.

Recalculate timing results from the repository root without downloading videos.

```bash
python3 code/validation/audit_video_timing.py --groups statistics/technical_validation/video_metadata_file_audit.csv
```

From the repository root, check the review totals without downloading the dataset.

```bash
python3 code/validation/stat_technical_validation.py
```

To run event-level checks, first obtain the [full dataset](https://doi.org/10.57760/sciencedb.017qa) and set the path to its root.

```bash
python -m pip install -r requirements.txt
export TLCD_DATASET_ROOT=/path/to/Dataset
python code/validation/stat_dataset_events.py
python code/validation/validate_dataset_integrity.py --dataset-root "$TLCD_DATASET_ROOT" --video-mode skip --output-dir local-audit
python code/validation/audit_video_timing.py --dataset-root "$TLCD_DATASET_ROOT" --output local-audit/timing.csv
```

See the [aggregate statistics](../../statistics/) and the [breakdown of corrections by field](../../statistics/technical_validation/README.md#repairs-to-retained-records).

The inventory command above checks that all seven videos exist. Its optional `probe` (default) and `decode` modes compare video duration with the JSON interval using a half-frame tolerance at 30 Hz. The CSV span in `structured_duration_s` is used only to describe the signal time axis.

The timing command reads all MP4 packet timestamps with PyAV and verifies the common 100 Hz axis of each event's four CSVs before counting matches. It requires a new output file. For full decoding and camera dimension checks, follow the [release checker instructions](../video_processing/README.md#current-h264-release-checker). The [timing results](../../statistics/technical_validation/README.md#video-validation) cover all events. The [decoding report](../../samples/validation_summary.json) covers the sample archives.
