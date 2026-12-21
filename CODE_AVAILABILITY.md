# TLCD 1.0 data and code

## Data access

[ScienceDB](https://doi.org/10.57760/sciencedb.017qa) hosts all **5,173 events** under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The dataset licence excludes third-party imagery and software.

The [sample guide](samples/README.md) links to 16 violation examples, one per city and event category, with archive checksums and video validation results.

## What the code covers

| Task | Published material |
| --- | --- |
| [Event processing](code/event_processing/) | S5 extracts vehicle, object and map signals. S6 builds the evidence chain. S7 produces the event JSON before final text review and camera parameter assignment. |
| [Correction example](code/event_processing/patches/) | S15 corrects lane and speed-limit information. S16 updates the evidence chain and regenerates the event JSON. |
| [Video processing](code/video_processing/) | Extract camera streams, convert them to 30 Hz and check the released H.264 videos by decoding every frame. |
| [Scene review](code/vlm_review/) | Generate auxiliary descriptions and driving suggestions and flag discrepancies for human review. |
| [Cross-city split](splits/) | Generate example assignments from the event JSON files and check for shared source segments and overlapping time windows across groups within each city. |
| [Validation](code/validation/) | Reproduce the [event statistics](statistics/), check the [review counts](statistics/technical_validation/) and verify file integrity and timing. |

See the [code guide](code/README.md) for the inputs to each step and its dependencies.
