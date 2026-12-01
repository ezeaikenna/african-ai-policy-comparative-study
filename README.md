# Research materials: Comparative analysis of five national AI policy documents in Africa

**Study title:** *From AI Principles to Specified Governance Mechanisms: A Comparative Analysis of Five National AI Policy Documents in Africa*  
**Author:** Leonard Ikenna Ezea  
**Affiliation:** Department of Computer Science/Informatics, Alex Ekwueme Federal University Ndufu-Alike, Ebonyi State, Nigeria  
**Corresponding author:** ezea.ikenna@funai.edu.ng  
**Materials version:** 2.1.2  
**Zenodo DOI (all versions):** https://doi.org/10.5281/zenodo.24717531  
**Archived version 2.1.1 DOI:** https://doi.org/10.5281/zenodo.24717532

## Purpose and scope

This repository provides the coding data, descriptive summaries, codebook, source register and a script used to regenerate the descriptive tables for a comparative documentary analysis of five national AI policy documents: Benin, Egypt, Kenya, Nigeria and Rwanda.

The unit of analysis is the national policy document. Ten governance dimensions are coded for each document, producing 50 country–dimension records. The coding framework distinguishes document specificity from provision status. Slash-separated provision-status values indicate mixed provision types/statuses and are explained in the codebook.

## Repository contents

- `data/country_dimension_coding.csv` — 50 country–dimension coding records, with evidence cues and page references.
- `data/country_summary.csv` — country-level descriptive score summaries.
- `data/dimension_summary.csv` — dimension-level descriptive summaries across the five documents.
- `documentation/CODEBOOK.md` — specificity scale, provision-status categories and coding boundaries.
- `documentation/METHODOLOGY.md` — corpus, unit of analysis, coding and aggregation procedures.
- `documentation/DATA_DICTIONARY.md` — definitions of the dataset fields, including combined provision-status values.
- `references/primary_policy_source_register.csv` — official links to the five primary policy documents.
- `scripts/reproduce_descriptive_summaries.py` — script to regenerate the summary CSV files from the 50-row coding dataset.

## Interpretation

The 0–3 scores measure the specificity of provisions in the reviewed policy texts. They are not measures of national implementation, legal compliance, institutional performance, or overall AI governance quality. Country totals and means are descriptive summaries of ordinal coding.

A score of 0 means that no identifiable provision was found in the reviewed document for that dimension. It does not establish that the country lacks relevant legislation, institutions or practice outside that document. A detailed proposal may receive a high specificity score while remaining a proposed rather than operational measure.

## Primary policy documents

The five official source links are listed in `references/primary_policy_source_register.csv`. The repository links to the government-hosted documents rather than redistributing copies of those documents. Readers should consult the issuing authorities for authoritative copies and any subsequent revisions.

## Reproducibility

The descriptive summary tables can be regenerated using Python 3.10 or later and the standard library:

```bash
python scripts/reproduce_descriptive_summaries.py
```

This script reproduces the descriptive country and dimension summaries from the supplied coding dataset. It does not reproduce the original documentary interpretation, independent source review, or the coding decisions themselves.

## Independent coding

The materials do not report completed second-coder results or inter-coder reliability statistics. Such statistics should only be reported after a genuinely independent researcher has completed the recoding and the agreement analysis has been conducted.

## Data availability

The documentary coding records, country and dimension summaries, codebook, methodology, data dictionary, primary policy source register and reproducibility script are archived openly on Zenodo. Cite all versions using the concept DOI: https://doi.org/10.5281/zenodo.24717531. The specific archived v2.1.1 release is available at https://doi.org/10.5281/zenodo.24717532. The national policy documents themselves remain available from the official government links listed in the repository.

## Citation

Ezea, L. I. (2026). *Research materials for: From AI Principles to Specified Governance Mechanisms: A Comparative Analysis of Five National AI Policy Documents in Africa* [Research materials]. Zenodo. https://doi.org/10.5281/zenodo.24717531

Please cite the associated research article separately when it is published.

## Licensing

The research data, coding records, codebook, methodology, data dictionary and associated documentation in this repository are made available under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence.

The Python reproducibility script in the `scripts/` directory is distributed under the MIT License.

Appropriate attribution to Leonard Ikenna Ezea and the repository should be provided when reusing or adapting these materials.
