
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [json.loads(line) for line in file if line.strip()]

print("=" * 60)
print("FINANCIAL DATA INSPECTION")
print("=" * 60)

for company in companies[:3]:

    profile = company.get("profile", {})
    financials = company.get("financials", {})
    years = financials.get("years", [])

    print("\nCompany:", profile.get("companyName"))
    print("Registration:", company.get("registrationNumber"))

    if not years:
        print("No financial records available.")
        continue

    for year in years:

        print("\nFinancial Year:", year.get("financialYear"))

        statements = year.get("statements", {})
        ratios = year.get("ratiosAndMetrics", {})

        print("\nStatement categories:")
        print(list(statements.keys()))

        print("\nFinancial ratios:")
        for category, metrics in ratios.items():
            print(f"\n{category}:")
            if isinstance(metrics, dict):
                for metric, value in metrics.items():
                    print(f"  {metric}: {value}")

print("\nInspection completed!")
