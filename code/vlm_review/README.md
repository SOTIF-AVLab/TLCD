# VLM-assisted scene review

The review scripts generate `Scenario_description_VLM` and `Driving_suggestion_VLM` and flag possible discrepancies between camera views and structured evidence. Reviewers determine the final compliance label.

[review_scenarios.py](review_scenarios.py) handles maximum speed and provides shared frame extraction, evidence sampling and API functions. The other `review_*` scripts cover minimum speed, following distance, lane change, continuous lane change and road marking. The matching `*_prompts.py` files contain the prompts. [lateraldis_vlm_batch.py](lateraldis_vlm_batch.py) uses structured measurements for lateral-distance descriptions and consistency checks.

## Previewing one maximum-speed event

The scripts use the working layout with camera files under `event_XX/video/mp4/`. The [released samples](../../samples/README.md) store the videos directly in `event_XX/video/`. To try the preview on a sample, use a separate working copy and place its MP4s in the `mp4/` subdirectory.

Install FFmpeg and FFprobe on `PATH`. Run this command from this directory with the maximum-speed category as the input root.

```bash
python review_scenarios.py \
  --dataset-root /path/to/working-copy/Nanjing_valid/01_MaxSpdlim \
  --output-dir /path/to/review-output \
  --event-limit 1 --overwrite --dry-run
```

`--overwrite` selects records even when they already contain auxiliary text. In a dry run the script extracts frames and checks the inputs locally without calling an API or editing the record.

## Running a review

For a live review, set `QWEN_API_KEY` or pass `--api-key-source`. Check the endpoint and model with `--base-url` and `--model` before removing `--dry-run`. A live request sends extracted frames and event information to the configured service. The script backs up the record, writes the review output and updates the auxiliary text in the working copy. Omit `--overwrite` to preserve existing descriptions and suggestions.
