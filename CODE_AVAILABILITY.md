# TLCD 1.0 data and code

## Data access

Use the [ScienceDB dataset record](https://doi.org/10.57760/sciencedb.017qa) to access the full set of **5,173 events**. The dataset licence is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The licence covers the dataset and does not grant rights to third-party imagery or the software in this repository.

The [`samples-v1.1` release](https://github.com/SOTIF-AVLab/TLCD/releases/tag/samples-v1.1) contains 16 representative events, one for each city and category. See the [sample guide](samples/README.md) for the archive manifest, checksums and video validation results. Record the dataset version or sample tag and the code commit used in your analysis.

## What the code covers

The [public code](code/) starts with event-level observations produced by the recording system. See the [environment and dependencies](requirements.txt) and the instructions in each folder.

| Task | Published material |
| --- | --- |
| [Event processing](code/event_processing/) | S5 creates `EgoInfo`, `ObjInfo` and `MapInfo`. S6 constructs the evidence chain. S7 generates the record JSON. |
| [Historical corrections](code/event_processing/patches/) | S8 and later utilities document specific changes to earlier files. They are separate from the routine processing steps. |
| [Video processing](code/video_processing/README.md) | Extraction, conversion to a fixed 30 Hz grid, placement of already masked files and a full-decoding checker for the distributed H.264/AVC videos. |
| [Cross-city split](splits/) | Generate the example assignments and counts from the 5,173 event JSON files with the Python standard library. The script checks for shared source segments and overlapping time windows across groups within each city. |
| [Validation](code/validation/) | Event, provision and scene summaries, review totals, file integrity and temporal checks. See the [counting notes](statistics/technical_validation/README.md) for the inputs to each review statistic. |

The video conversion programs produce an intermediate HEVC stream. The licence-plate detector and masking encoder that produced the distributed H.264 files are outside this package. The S7 output precedes final text editing and `camera_set_id` assignment. Figure rendering and the vehicle's acquisition software are also outside the published code.

## VLM-assisted review

The [Qwen review scripts](code/vlm_review/) cover maximum speed, minimum speed, following distance, lane change, continuous lane change and road marking. Lateral distance has a separate data-based description and consistency check. No standalone Qwen entry point is distributed for overtaking.

Supply `QWEN_API_KEY` at runtime or use the external credential file option. Follow the API provider's terms. Scene descriptions and driving suggestions are auxiliary text. The final compliance label is confirmed by human review.
