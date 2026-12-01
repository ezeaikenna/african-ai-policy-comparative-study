# Codebook

## Unit of analysis

The unit of analysis is a provision or set of related provisions within one of the five selected national AI policy documents. Each document is coded across ten governance dimensions, resulting in 50 country–dimension records.

## Specificity scale

- **0 — No identifiable provision:** no provision relevant to the dimension was identified in the reviewed policy text.
- **1 — General principle:** a broad value, aspiration or general commitment is stated without a specified operational mechanism.
- **2 — Partly specified mechanism:** a recommended, proposed or partly described mechanism is present.
- **3 — Detailed mechanism:** the document specifies a named institution, procedure, indicator, assigned responsibility, quantified mechanism or comparable detail.

The scale measures specificity in the document. It does not measure whether the provision has been implemented.

## Provision-status categories

- **S1 — Existing legal or institutional basis:** the document identifies an existing law or institution as the basis for the provision.
- **S2 — Specified strategy mechanism or assigned responsibility:** the strategy specifies an action, role or mechanism.
- **S3 — Proposed future action:** the provision is planned or proposed and is not thereby established as operational.
- **S4 — Principle or aspiration only:** the text states a general principle or commitment without a specified operational mechanism.
- **S5 — No identifiable provision:** no relevant provision was identified in the reviewed policy text.

Specificity and provision status are coded separately. For example, a detailed proposed mechanism can receive a specificity score of 3 and a status of S3.

### Combined provision-status codes

A slash-separated status (for example, `S1/S3`, `S2/S3` or `S1/S2/S3`) indicates that the evidence recorded for that country–dimension contains more than one provision type or status. Each component retains its definition above; the combined code is not a new category and does not mean that all elements share the same operational status. The evidence cue and coding interpretation identify the relevant mixture where the source record allows it. Do not collapse a combined code into a single status or infer that a proposed element is already operational.

## Governance dimensions

1. Accountability
2. Transparency
3. Data governance
4. Fairness
5. AI auditing
6. Impact assessment
7. Funding
8. Monitoring
9. Public participation
10. Enforcement

## Coding boundaries

- Cybersecurity auditing is not automatically treated as AI-system auditing.
- Risk classification is not automatically treated as an AI impact assessment procedure.
- One-off consultation during policy development is not automatically treated as a permanent public-participation mechanism.
- A proposed institution is not coded or described as an existing institution unless the document establishes that status.
- An estimated funding envelope or proposed fund is not treated as evidence of appropriation or disbursement.
- A score of 0/S5 is limited to the reviewed policy document and does not establish the absence of related law or practice elsewhere.

## Aggregation and interpretation

For each country, the ten dimension scores are summed to produce a descriptive total out of 30; the mean is the total divided by ten. For each dimension, the mean is calculated across the five documents. These are descriptive summaries of ordinal document-specificity scores. They should not be interpreted as inferential statistics, implementation measures or definitive rankings of national AI governance performance.

## Record-level interpretation

The `coding_interpretation` field in the dataset explains the specific evidence-to-score reasoning for each country–dimension record. These explanations are bounded to the cited evidence cues and reviewed policy text. They do not add claims about implementation beyond what the recorded status supports.
