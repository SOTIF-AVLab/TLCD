# Validation and statistics

- `stat_dataset_events.py`: reproduce city, category, provision, driving-mode, and compliance counts.
- `stat_scene_diversity.py`: assign preliminary scene labels. The [final tables](../../statistics/scene_diversity/) include manual decisions.
- `stat_technical_validation.py` checks [all stages of event curation](../../statistics/technical_validation/README.md) using the initial counts, reported review totals and release inventory for each city. The optional `--others-root` argument regenerates the initial counts from the original processing files.
- `validate_dataset_integrity.py`: validate the event directory structure, required files, JSON fields, and temporal consistency.
- `validate_video_integrity.py`: inspect MP4 metadata and decoding integrity.

From the repository root, check the review totals without downloading the dataset.

```bash
python3 code/validation/stat_technical_validation.py
```

To run event-level checks, first obtain the [full dataset](https://doi.org/10.57760/sciencedb.017qa) and set the path to its root.

```bash
python -m pip install -r requirements.txt
export TLCD_DATASET_ROOT=/path/to/Dataset
python code/validation/stat_dataset_events.py
python code/validation/validate_dataset_integrity.py --dataset-root "$TLCD_DATASET_ROOT"
```

Published aggregate outputs are stored in [`../../statistics/`](../../statistics/). Figure-rendering programs are intentionally not included in the public code package.

For the current reduced H.264 event layout, use [`../video_processing/audit_final_videos.py`](../video_processing/audit_final_videos.py) and its documented environment. See the [video-validation details](../../statistics/technical_validation/README.md) and [sample results](../../samples/validation_summary.json), which cover the 16 public sample events.
