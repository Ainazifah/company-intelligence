
import json
from pathlib import Path
from collections import Counter

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

status_counts = Counter()
role_counts = Counter()
case_type_counts = Counter()

for company in companies:
    cases = company.get("litigation", {}).get("cases", [])

    for case in cases:
        status_counts[case.get("status", "Unknown")] += 1
        role_counts[case.get("role", "Unknown")] += 1
        case_type_counts[case.get("caseType", "Unknown")] += 1

print("=" * 50)
print("LITIGATION ANALYSIS")
print("=" * 50)

print("\nCASE STATUS:")
for status, count in status_counts.most_common():
    print(f"{status}: {count}")

print("\nCOMPANY ROLE:")
for role, count in role_counts.most_common():
    print(f"{role}: {count}")

print("\nCASE TYPE:")
for case_type, count in case_type_counts.most_common():
    print(f"{case_type}: {count}")

print("\nAnalysis completed!")
