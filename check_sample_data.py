
import json
from pathlib import Path

INPUT_FILE = Path("data/companies.jsonl")

TARGET_IDS = [
    "SYN-000286",
    "SYN-000545",
    "SYN-000165"
]


def load_companies():
    companies = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                companies.append(json.loads(line))

    return companies


def inspect_company(company):
    profile = company.get("profile", {})
    financial_years = company.get("financials", {}).get("years", [])
    cases = company.get("litigation", {}).get("cases", [])

    print("\n" + "=" * 70)
    print(f"COMPANY: {profile.get('companyName')}")
    print(f"Registration: {company.get('registrationNumber')}")
    print(f"Status: {profile.get('status')}")
    print(f"Industry: {profile.get('industry')}")
    print(f"State: {profile.get('state')}")
    print(f"Nature of business: {profile.get('natureOfBusiness')}")

    print("\nFINANCIAL YEARS AND AUDIT OPINIONS")

    for year in financial_years:
        print(
            f"Year: {year.get('financialYear')} | "
            f"Audit opinion: {year.get('audit', {}).get('opinion')}"
        )

    print("\nLITIGATION CASES")
    print(f"Total cases: {len(cases)}")

    for case in cases:
        print(
            f"Case: {case.get('caseNumber')} | "
            f"Type: {case.get('caseType')} | "
            f"Role: {case.get('role')} | "
            f"Status: {case.get('status')} | "
            f"Claim: RM{case.get('claimAmount')}"
        )


def main():
    companies = load_companies()

    for company in companies:
        if company.get("registrationNumber") in TARGET_IDS:
            inspect_company(company)


if __name__ == "__main__":
    main()
