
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
print("WINDING-UP PETITION ANALYSIS")
print("=" * 65)

total_cases = 0

for company in companies:
    profile = company.get("profile", {})
    cases = company.get("litigation", {}).get("cases", [])

    winding_up_cases = [
        case for case in cases
        if case.get("caseType") == "Winding-up petition"
    ]

    if winding_up_cases:
        for case in winding_up_cases:
            total_cases += 1

            print("\nCompany:", profile.get("companyName"))
            print("Registration:", company.get("registrationNumber"))
            print("Company status:", profile.get("status"))
            print("Case number:", case.get("caseNumber"))
            print("Role:", case.get("role"))
            print("Filed on:", case.get("filedOn"))
            print("Case status:", case.get("status"))
            print("Claim amount:", case.get("claimAmount"))
            print("-" * 65)

print("\nTotal winding-up petitions:", total_cases)
