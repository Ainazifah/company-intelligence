
import json

with open("data/companies.jsonl", "r", encoding="utf-8") as file:
    companies = [json.loads(line) for line in file if line.strip()]

company = next(
    item for item in companies
    if item["registrationNumber"] == "SYN-000067"
)

for year in company.get("financials", {}).get("years", []):
    print(f"\nFinancial Year: {year.get('financialYear')}")

    ratios = year.get("ratiosAndMetrics", {})

    print("Available ratio categories:", list(ratios.keys()))

    print("\nLiquidity:")
    print(json.dumps(
        ratios.get("liquidityAndCashFlow", {}),
        indent=2
    ))

    print("\nCapital Structure:")
    print(json.dumps(
        ratios.get("capitalStructure", {}),
        indent=2
    ))
