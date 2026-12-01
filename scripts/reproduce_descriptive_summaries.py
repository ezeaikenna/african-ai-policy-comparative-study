#!/usr/bin/env python3
"""Reproduce descriptive country and dimension summaries from the public coding CSV."""
from pathlib import Path
import csv
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "country_dimension_coding.csv"
COUNTRY_OUT = ROOT / "data" / "country_summary.csv"
DIMENSION_OUT = ROOT / "data" / "dimension_summary.csv"

COUNTRY_ORDER = ["Nigeria", "Benin", "Rwanda", "Egypt", "Kenya"]
DIMENSIONS = [
    "Accountability", "Transparency", "Data governance", "Fairness",
    "AI auditing", "Impact assessment", "Funding", "Monitoring",
    "Public participation", "Enforcement",
]

def main():
    if not SOURCE.exists():
        raise FileNotFoundError(SOURCE)
    records = {}
    with SOURCE.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = (row["country"], row["governance_dimension"])
            if key in records:
                raise ValueError(f"Duplicate record: {key}")
            score = int(row["specificity_score_0_to_3"])
            if score not in (0, 1, 2, 3):
                raise ValueError(f"Invalid score for {key}: {score}")
            records[key] = score

    expected = {(c, d) for c in COUNTRY_ORDER for d in DIMENSIONS}
    if set(records) != expected:
        raise ValueError(
            f"Expected 50 records (5 countries x 10 dimensions); "
            f"found {len(records)}. Missing={expected-set(records)}; "
            f"unexpected={set(records)-expected}"
        )

    country_fields = ["country"] + [
        d.lower().replace(" ", "_") for d in DIMENSIONS
    ] + ["total_score_out_of_30", "mean_specificity_out_of_3"]
    with COUNTRY_OUT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=country_fields)
        writer.writeheader()
        for country in COUNTRY_ORDER:
            values = [records[(country, d)] for d in DIMENSIONS]
            row = {"country": country,
                   "total_score_out_of_30": sum(values),
                   "mean_specificity_out_of_3": round(sum(values)/10, 2)}
            row.update({d.lower().replace(" ", "_"): records[(country, d)]
                        for d in DIMENSIONS})
            writer.writerow(row)

    dimension_fields = [
        "governance_dimension", "mean_specificity_0_to_3",
        "documents_scoring_3", "documents_scoring_0", "number_of_documents"
    ]
    with DIMENSION_OUT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=dimension_fields)
        writer.writeheader()
        for dimension in DIMENSIONS:
            values = [records[(c, dimension)] for c in COUNTRY_ORDER]
            writer.writerow({
                "governance_dimension": dimension,
                "mean_specificity_0_to_3": round(sum(values)/5, 2),
                "documents_scoring_3": sum(v == 3 for v in values),
                "documents_scoring_0": sum(v == 0 for v in values),
                "number_of_documents": 5,
            })

    print("Validated 50 records across five countries and ten dimensions.")
    print("Recreated country_summary.csv and dimension_summary.csv.")
    print("These are descriptive document-specificity summaries, not implementation measures.")

if __name__ == "__main__":
    main()
