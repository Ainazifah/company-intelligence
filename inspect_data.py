
import json
from pathlib import Path

# 1. Locate the company dataset
DATA_PATH = Path("data/companies.jsonl")

# 2. Read all company records
companies = []

with DATA_PATH.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        try:
            company = json.loads(line)
            companies.append(company)
        except json.JSONDecodeError as error:
            print(f"Error on line {line_number}: {error}")

# 3. Display general information
print("=" * 50)
print("COMPANY INTELLIGENCE - DATA INSPECTION")
print("=" * 50)

print(f"\nTotal companies: {len(companies)}")

# 4. Inspect the first company
if companies:
    first_company = companies[0]

    print("\n--- FIRST COMPANY ---")
    print("Registration Number:", first_company.get("registrationNumber"))

    # Profile
    profile = first_company.get("profile", {})
    print("\nProfile fields:")
    print(list(profile.keys()))

    # Relationships
    relationships = first_company.get("relationships", {})
    print("\nRelationships fields:")
    print(list(relationships.keys()))

    # Financials
    financials = first_company.get("financials", {})
    years = financials.get("years", [])

    print("\nFinancial years available:", len(years))

    if years:
        print("Financial fields:")
        print(list(years[0].keys()))

    # Litigation
    litigation = first_company.get("litigation", {})
    cases = litigation.get("cases", [])

    print("\nTotal litigation cases:", len(cases))

print("\nData inspection completed!")

