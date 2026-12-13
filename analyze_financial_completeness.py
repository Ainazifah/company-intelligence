
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

print("=" * 60)
print("FINANCIAL YEAR COMPLETENESS")
print("=" * 60)

year_counts = {}
companies_without_financials = []

for company in companies:
    financial_years = company.get("financials", {}).get("years", [])

    count = len(financial_years)
    year_counts[count] = year_counts.get(count, 0) + 1

    if count == 0:
        companies_without_financials.append(
            company["profile"]["companyName"]
        )

print("\nNumber of financial years per company:")

for years, count in sorted(year_counts.items()):
    print(f"{years} financial years: {count} companies")

print("\nCompanies without financial records:")

if companies_without_financials:
    for name in companies_without_financials:
        print("-", name)
else:
    print("None")

print("\nAnalysis completed!")
