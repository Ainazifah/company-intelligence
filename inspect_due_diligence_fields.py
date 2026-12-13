
import json
from pathlib import Path

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

for company in companies[:3]:

    print("\n" + "=" * 60)
    print("COMPANY:", company.get("profile", {}).get("companyName"))
    print("REGISTRATION:", company.get("registrationNumber"))
    print("=" * 60)

    # Inspect directors and shareholders
    relationships = company.get("relationships", {})

    print("\nDIRECTORS:")
    print(json.dumps(
        relationships.get("directors", []),
        indent=2
    ))

    print("\nSHAREHOLDERS:")
    print(json.dumps(
        relationships.get("shareholders", []),
        indent=2
    ))

    # Inspect litigation information
    print("\nLITIGATION:")
    print(json.dumps(
        company.get("litigation", []),
        indent=2
    ))

print("\nInspection completed!")
