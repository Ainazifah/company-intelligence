
import json
from pathlib import Path

# Location of our company dataset
DATA_PATH = Path("data/companies.jsonl")

# Financial statement fields we want to inspect
IMPORTANT_FIELDS = [
    "revenue",
    "costOfSales",
    "grossProfit",
    "operatingExpenses",
    "operatingProfit",
    "profitAfterTax",
    "cash",
    "tradeReceivables",
    "inventory",
    "currentAssets",
    "currentLiabilities",
    "totalAssets",
    "totalLiabilities",
    "totalEquity",
    "tradePayables",
    "borrowings",
    "operatingCashFlow",
    "capitalExpenditure",
]

# Load company records from JSONL file
with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

print("=" * 65)
print("COMPANY FINANCIAL STATEMENTS")
print("=" * 65)

# Inspect the first three companies
for company in companies[:3]:

    profile = company.get("profile", {})
    financials = company.get("financials", {})
    years = financials.get("years", [])

    print("\n" + "=" * 65)
    print("Company:", profile.get("companyName"))
    print("Registration:", company.get("registrationNumber"))
    print("=" * 65)

    # Display financial information for each year
    for year in years:

        statements = year.get("statements", {})

        print("\nFinancial Year:", year.get("financialYear"))
        print("-" * 45)

        for field in IMPORTANT_FIELDS:

            value = statements.get(field)

            if value is None:
                print(f"{field:25}: Not available")

            elif isinstance(value, (int, float)):
                print(f"{field:25}: {value:,.2f}")

            else:
                print(f"{field:25}: {value}")

print("\nInspection completed!")
