# Processing and validation code

## Working with released events

- [Validation](validation/) reproduces the event statistics and checks the file structure, CSV time axes and video timestamps.
- The [H.264 release checker](video_processing/README.md#current-h264-release-checker) decodes all seven camera views and verifies frame counts and image dimensions.
- The [cross-city split](../splits/) groups events for training and evaluation.

## Preparing event records

| Directory | Inputs and outputs |
| --- | --- |
| [Event processing](event_processing/) | MATLAB and Python scripts convert recorded event windows into four CSV files and one JSON record. A [speed-limit correction example](event_processing/patches/) shows how a change propagates through these files. |
| [Video processing](video_processing/) | The extraction and conversion scripts use the original camera streams and event timestamps to produce fixed-rate video before masking. |
| [Scene review](vlm_review/) | The review scripts use event data to generate auxiliary text and flag potential inconsistencies. |

The [dataset](https://doi.org/10.57760/sciencedb.017qa) contains the processed events. The preparation scripts for structured signals and video extraction require the original road-test inputs.
