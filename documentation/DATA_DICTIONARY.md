# Data dictionary

File: `data/country_dimension_coding.csv`

| Field | Definition |
|---|---|
| `country` | Country whose national AI policy document is coded. |
| `governance_dimension` | One of the ten governance dimensions in the codebook. |
| `specificity_score_0_to_3` | Ordinal assessment of how specifically the reviewed policy text addresses the dimension, from 0 to 3. |
| `provision_status` | Separate S1–S5 category describing the status or form of the provision. |
| `evidence_and_page_reference` | Concise evidence cue and page reference(s) in the reviewed policy document. |
| `coding_interpretation` | Explanation of the assigned specificity score and its interpretation. |

## Summary files

- `country_summary.csv`: one row per country, with the ten dimension scores, total out of 30 and mean specificity out of 3.
- `dimension_summary.csv`: one row per governance dimension, with the mean score and counts of documents scoring 0 or 3.

## Provision-status values

The `provision_status` field uses S1–S5 as defined in `CODEBOOK.md`. Slash-separated values such as `S1/S3` are combined codes: they indicate that the evidence record contains multiple provision types/statuses. Each component must be interpreted separately. A combined value is not an additional status category and must not be read as meaning that all provisions are operational.
