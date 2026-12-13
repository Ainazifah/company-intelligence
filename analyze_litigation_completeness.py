
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

fields = [
    "caseNumber",
    "caseType",
    "court",
    "role",
    "filedOn",
    "status",
    "claimAmount",
]

total_cases = 0
field_counts = {field: 0 for field in fields}

for company in companies:
    cases = company.get("litigation", {}).get("cases", [])

    for case in cases:
        total_cases += 1

        for field in fields:
            if case.get(field) is not None:
                field_counts[field] += 1

print("=" * 60)
print("LITIGATION FIELD COMPLETENESS")
print("=" * 60)

print(f"\nTotal litigation cases: {total_cases}")

for field, count in field_counts.items():
    percentage = count / total_cases * 100 if total_cases else 0

    print(f"\n{field}")
    print(f"Available: {count}/{total_cases} ({percentage:.1f}%)")
    print(f"Missing: {total_cases - count}")

print("\nAnalysis completed!")
