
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
    "revenue",
    "grossProfit",
    "operatingProfit",
    "profitAfterTax",
    "cash",
    "currentAssets",
    "currentLiabilities",
    "totalAssets",
    "totalLiabilities",
    "totalEquity",
    "operatingCashFlow",
    "borrowings",
]

total_years = 0
field_counts = {field: 0 for field in fields}

for company in companies:
    years = company.get("financials", {}).get("years", [])

    for year in years:
        total_years += 1
        statements = year.get("statements", {})

        for field in fields:
            if statements.get(field) is not None:
                field_counts[field] += 1

print("=" * 60)
print("FINANCIAL FIELD COMPLETENESS")
print("=" * 60)

print(f"\nTotal financial-year records: {total_years}")

for field, count in field_counts.items():
    percentage = count / total_years * 100 if total_years else 0

    print(f"\n{field}")
    print(f"Available: {count}/{total_years} ({percentage:.1f}%)")
    print(f"Missing: {total_years - count}")

print("\nAnalysis completed!")
