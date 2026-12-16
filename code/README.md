# Processing and validation code

This directory contains the custom code used after event-triggered acquisition to construct and validate TLCD 1.0.

| Directory | Purpose |
| --- | --- |
| [`event_processing/`](event_processing/) | Generate the three structured CSV inputs, build `EvidenceChain.csv`, create `record.json`, and document historical correction scripts. |
| [`video_processing/`](video_processing/) | Historical fixed-30-Hz HEVC extraction/conversion, promotion of already-masked videos, and read-only full-decoding validation of current H.264 samples. The masking detector/encoder itself is not included; see the scope notes. |
| [`vlm_review/`](vlm_review/) | Generate auxiliary scene descriptions and driving suggestions and flag questionable cases for manual review. |
| [`validation/`](validation/) | Reproduce dataset statistics and run structural, temporal, and video-integrity checks. |

Processing starts at S5 with the event windows recorded by the acquisition platform.

Set `TLCD_DATA_ROOT` for the MATLAB S5–S6 scripts. The VLM programs read the API credential from `QWEN_API_KEY` or an external key file.

The [historical patches](event_processing/patches/) document earlier corrections. New events use S5–S7. Check project-specific paths before running any patch.
