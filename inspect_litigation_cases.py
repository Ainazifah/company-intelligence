
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

print("=" * 65)
print("LITIGATION CASE INSPECTION")
print("=" * 65)

companies_with_cases = []

for company in companies:
    litigation = company.get("litigation", {})
    cases = litigation.get("cases", [])

    if cases:
        companies_with_cases.append(company)

print("\nCompanies with recorded cases:", len(companies_with_cases))

for company in companies_with_cases[:3]:
    profile = company.get("profile", {})
    cases = company.get("litigation", {}).get("cases", [])

    print("\n" + "=" * 65)
    print("Company:", profile.get("companyName"))
    print("Registration:", company.get("registrationNumber"))
    print("Number of cases:", len(cases))
    print("=" * 65)

    for index, case in enumerate(cases, start=1):
        print(f"\nCASE {index}:")
        print(json.dumps(case, indent=2))

print("\nInspection completed!")
