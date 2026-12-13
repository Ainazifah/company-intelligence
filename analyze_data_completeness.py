
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

total = len(companies)

print("=" * 60)
print("DATA COMPLETENESS ANALYSIS")
print("=" * 60)


checks = {
    "Company profile": lambda c: bool(c.get("profile")),
    "Industry": lambda c: bool(c.get("profile", {}).get("industry")),
    "Business description": lambda c: bool(c.get("profile", {}).get("natureOfBusiness")),
    "Directors": lambda c: bool(
        c.get("relationships", {}).get("directors", [])
    ),
    "Shareholders": lambda c: bool(
        c.get("relationships", {}).get("shareholders", [])
    ),
    "Financial records": lambda c: bool(c.get("financials")),
    "Litigation information": lambda c: "litigation" in c,
}


for name, check in checks.items():
    available = sum(1 for company in companies if check(company))
    missing = total - available
    percentage = available / total * 100

    print(f"\n{name}")
    print(f"Available: {available}/{total} ({percentage:.1f}%)")
    print(f"Missing: {missing}/{total}")

print("\nAnalysis completed!")
