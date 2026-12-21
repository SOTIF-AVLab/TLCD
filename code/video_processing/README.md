# Video processing

Each [released sample](../../samples/README.md) contains seven masked H.264/AVC videos at 30 Hz in the event’s `video/` directory.

## Current H.264 release checker

[audit_final_videos.py](audit_final_videos.py) decodes every frame in each of the seven camera views. It checks the codec, frame rate, dimensions in `camera_parameters.json` and the frame count against the interval `T` in seconds from `Timestamp` in `*_record.json`. The count must be within half a frame of `30T`.

Run the following commands from this directory in a Python environment for the checker. The input root should contain `camera_parameters.json` and the city folders. Choose a new report path.

```bash
python -m pip install -r requirements-final-video.txt
python audit_final_videos.py \
  --dataset-root /path/to/extracted-samples \
  --output /path/to/new-final-video-report.json
```

By default the checker processes all events under the input root. Repeat `--event CITY/CATEGORY/SEGMENT/event_XX` to select specific events. The report includes the selection and results for each video. The [timing audit](../../statistics/technical_validation/README.md#video-validation) compares presentation timestamps with CSV sampling times.

To run the regression tests from this directory, use `python -m unittest discover -s tests -v`.

## Preparing video from road-test recordings

The following scripts require the original camera streams and a working copy of the event records. They produce HEVC video before licence-plate masking and H.264 encoding. The release checker above runs directly on the distributed files.

Use Python 3.10 or newer, FFmpeg and FFprobe. Install the conversion dependencies in a separate environment because the converter and checker use different PyAV versions.

### Extracting event windows

[extract_valid_videos_from_record_timestamps.py](extract_valid_videos_from_record_timestamps.py) reads the seven camera streams from the original ROS bags. It uses each event’s timestamp interval and writes the extracted clips under `video/mp4/` in the working copy.

```bash
python -m pip install -r requirements-fixed-fps.txt
export TLCD_NANJING_SOURCE_ROOT=/path/to/recordings/Nanjing
export TLCD_CHANGCHUN_SOURCE_ROOT=/path/to/recordings/Changchun
export TLCD_NANJING_VALID_ROOT=/path/to/working-copy/Nanjing_valid
export TLCD_CHANGCHUN_VALID_ROOT=/path/to/working-copy/Changchun_valid
python extract_valid_videos_from_record_timestamps.py
```

### Converting to 30 Hz

The [single-event converter](regenerate_fixed_fps_event_videos.py) selects the nearest available camera frame at each point on the 30 Hz grid. The [batch converter](regenerate_all_fixed_fps_videos.py) and [conversion audit](audit_fixed_fps_dataset.py) expect the seven source MP4s directly under each event’s `video/` directory. For freshly extracted clips, copy them from `video/mp4/` to `video/` in a separate preparation tree before running these commands.

```bash
ROOT=/path/to/preparation-tree
python regenerate_all_fixed_fps_videos.py \
  --dataset-root "$ROOT" --fps 30 --timing-source event-window --encoder libx265 \
  --event-manifest "$ROOT/events.json" --status-log "$ROOT/conversion.jsonl"
python audit_fixed_fps_dataset.py \
  --dataset-root "$ROOT" --fps 30 --encoder libx265 \
  --event-manifest "$ROOT/events.json" --report "$ROOT/conversion-audit.json"
```
