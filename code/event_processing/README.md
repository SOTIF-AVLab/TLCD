# Event processing

These programs run on a working copy of city-level source data. The [released records](../../DATASET_INFO.md) already contain the resulting CSV and JSON files.

| Stage | Inputs and outputs |
| --- | --- |
| [S5](s5_structured_inputs/) | Extract `EgoInfo.csv`, `ObjInfo.csv` and `MapInfo.csv` from the recorded signals and event intervals. |
| [S6](s6_evidence_chain/) | Combine the three signal tables with category-specific monitoring variables to generate `EvidenceChain.csv`. |
| [S7](s7_record_json/) | Read the evidence chain and event metadata to generate `*_record.json`. |

## Running the scripts

From this directory in MATLAB, point `TLCD_DATA_ROOT` to a city directory containing the dated source folders. The two drivers run all eight categories and load the shared [helpers](helpers/).

```matlab
setenv('TLCD_DATA_ROOT', '/path/to/Nanjing')
addpath('s5_structured_inputs', 's6_evidence_chain')
S5_run_selected_Event_input
S6_run_selected_Evidence_chain
```

Run S7 in a shell from this directory with the same city path.

```bash
python s7_record_json/S7_run_all.py --root /path/to/Nanjing
```

## Correcting a speed limit

The [S15 and S16 example](patches/) shows how a corrected lane assignment changes the speed limit used by the evidence chain and the event summary. See the [repair counts by field](../../statistics/technical_validation/README.md#repairs-to-retained-records) for the impact of corrections across TLCD 1.0.
