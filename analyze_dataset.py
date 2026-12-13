
import json
from pathlib import Path
from collections import Counter

DATA_PATH = Path("data/companies.jsonl")

with DATA_PATH.open("r", encoding="utf-8") as file:
    companies = [json.loads(line) for line in file if line.strip()]

print("=" * 55)
print("COMPANY DATASET - OVERALL ANALYSIS")
print("=" * 55)

# Industry distribution
industries = Counter(
    c["profile"].get("industry", "Unknown")
    for c in companies
)

print("\n1. INDUSTRIES")
for industry, count in industries.most_common():
    print(f"{industry}: {count}")

# Company status
statuses = Counter(
    c["profile"].get("status", "Unknown")
    for c in companies
)

print("\n2. COMPANY STATUS")
for status, count in statuses.items():
    print(f"{status}: {count}")

# Litigation distribution
litigation_counts = [
    len(c.get("litigation", {}).get("cases", []))
    for c in companies
]

print("\n3. LITIGATION")
print("Companies with recorded cases:",
      sum(count > 0 for count in litigation_counts))
print("Companies without recorded cases:",
      sum(count == 0 for count in litigation_counts))
print("Total recorded cases:", sum(litigation_counts))

# Financial year coverage
financial_year_counts = [
    len(c.get("financials", {}).get("years", []))
    for c in companies
]

print("\n4. FINANCIAL DATA")
print("Average financial years:",
      round(sum(financial_year_counts) / len(companies), 2))
print("Companies with no financial years:",
      sum(count == 0 for count in financial_year_counts))

# Ownership information
print("\n5. RELATIONSHIPS")

total_directors = sum(
    len(c.get("relationships", {}).get("directors", []))
    for c in companies
)

total_shareholders = sum(
    len(c.get("relationships", {}).get("shareholders", []))
    for c in companies
)

print("Total directors:", total_directors)
print("Total shareholders:", total_shareholders)

print("\nAnalysis completed!")
