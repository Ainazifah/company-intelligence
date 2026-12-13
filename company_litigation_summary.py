
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

print("=" * 75)
print("COMPANY-LEVEL LITIGATION SUMMARY")
print("=" * 75)

for company in companies:
    profile = company.get("profile", {})
    cases = company.get("litigation", {}).get("cases", [])

    if not cases:
        continue

    winding_up_cases = [
        case for case in cases
        if case.get("caseType") == "Winding-up petition"
    ]

    pending_cases = [
        case for case in cases
        if case.get("status") == "Pending"
    ]

    defendant_cases = [
        case for case in cases
        if case.get("role") == "defendant"
    ]

    print("\nCompany:", profile.get("companyName"))
    print("Registration:", company.get("registrationNumber"))
    print("Profile status:", profile.get("status"))
    print("Total cases:", len(cases))
    print("Defendant cases:", len(defendant_cases))
    print("Pending cases:", len(pending_cases))
    print("Winding-up petitions:", len(winding_up_cases))

    print("-" * 75)

print("\nSummary completed!")
