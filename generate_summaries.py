
import json
from pathlib import Path


import os
from dotenv import load_dotenv
from google import genai

INPUT_FILE = Path("data/companies.jsonl")
OUTPUT_FILE = Path("summaries/v1.jsonl")


def load_companies():
    companies = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                companies.append(json.loads(line))
                

    return companies

def select_sample_companies(companies, sample_size=10):
    selected = []
    selected_ids = set()

    def add_company(company):
        reg_no = company.get("registrationNumber")

        if reg_no not in selected_ids and len(selected) < sample_size:
            selected.append(company)
            selected_ids.add(reg_no)

    # 1. Include our three previously tested companies
    test_ids = [
        "SYN-000029",  # Unity Global Trading
        "SYN-000067",  # Jaya Prima Travel
        "SYN-000286"   # Cahaya Seri Catering
    ]

    for reg_no in test_ids:
        company = next(
            (c for c in companies
             if c.get("registrationNumber") == reg_no),
            None
        )
        if company:
            add_company(company)

    # 2. Include a company with no financial records
    for company in companies:
        years = company.get("financials", {}).get("years", [])
        if not years:
            add_company(company)
            break

    # 3. Include a company with Winding up profile status
    for company in companies:
        if company.get("profile", {}).get("status", "").lower() == "winding up":
            add_company(company)
            break

    # 4. Include a company with litigation records
    for company in companies:
        cases = company.get("litigation", {}).get("cases", [])
        if cases:
            add_company(company)
            break

    # 5. Add companies from different industries
    selected_industries = {
        c.get("profile", {}).get("industry")
        for c in selected
    }

    for company in companies:
        industry = company.get("profile", {}).get("industry")

        if industry not in selected_industries:
            add_company(company)
            selected_industries.add(industry)

    # 6. Fill any remaining spaces
    for company in companies:
        add_company(company)

    return selected

def build_company_facts(company):
    profile = company.get("profile", {})
    financial_years = company.get("financials", {}).get("years", [])
    relationships = company.get("relationships", {})
    litigation_cases = company.get("litigation", {}).get("cases", [])

    # Sort financial years from oldest to newest
    financial_years = sorted(
        financial_years,
        key=lambda item: item["financialYear"]
    )

    financial_data = []

    for year in financial_years:
        statements = year.get("statements", {})
        ratios = year.get("ratiosAndMetrics", {})
        profitability = ratios.get("profitability", {})
        liquidity = ratios.get("liquidityAndCashFlow", {})
        capital_structure = ratios.get("capitalStructure", {})

        financial_data.append({
            "year": year.get("financialYear"),
            "revenue": statements.get("revenue"),
            "profit_after_tax": statements.get("profitAfterTax"),
            "net_profit_margin": profitability.get("netProfitMargin"),
            "operating_cash_flow": statements.get("operatingCashFlow"),
            "quick_ratio": liquidity.get("quickRatio"),
            "leverage_ratio": capital_structure.get("leverageRatio"),
            "audit_opinion": year.get("audit", {}).get("opinion")
        })

    facts = {
        "registration_number": company.get("registrationNumber"),

        "profile": {
            "name": profile.get("companyName"),
            "status": profile.get("status"),
            "industry": profile.get("industry"),
            "state": profile.get("state"),
            "incorporation_date": profile.get("incorporationDate"),
            "nature_of_business": profile.get("natureOfBusiness")
        },

        "financial_years": financial_data,

        "directors": relationships.get("directors", []),

        "shareholders": relationships.get("shareholders", []),

        "litigation_cases": litigation_cases
    }

    return facts


def generate_ai_summary(facts):
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY was not found.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are a company intelligence analyst supporting a procurement team.

Write a concise, professional company due diligence summary
using ONLY the company information provided below.

COMPANY INFORMATION:
{json.dumps(facts, indent=2, ensure_ascii=False)}

Include these sections:

1. Company Overview
2. Financial Assessment
3. Ownership & Management
4. Legal & Litigation
5. Due Diligence Observations

Important rules:
- Do not invent information.
- Do not create financial figures that are not provided.
- Explain financial trends using the available years.
- Distinguish revenue growth from profit growth.
- Do not treat a company as trustworthy or untrustworthy
  without sufficient evidence.
- If there are no recorded litigation cases, say that
  no cases are recorded in the supplied dataset.
- Explain that missing litigation records do not prove
  the absence of legal issues.
- Use cautious, evidence-based language.
- Keep the summary around 150-250 words.
- Return only the summary, without additional commentary.
- Do not describe an unqualified audit opinion as a guarantee
  of financial health or absence of risk.
- Do not use vague conclusions such as "financially stable"
  unless directly supported by the provided data.
- Clearly distinguish observed facts from potential concerns.
- Recommend further review rather than making a final
  procurement decision.
- Display all financial amounts in Malaysian Ringgit (RM).
- Convert decimal financial ratios into percentages when appropriate.
  For example, 0.0222 should be written as 2.22%.
- Use clear, non-technical language where possible.
- Do not expose raw field names such as "net_profit_margin".
- If leverage and liquidity ratios are provided, explain
  their trends where relevant.
- Describe negative operating cash flow as negative
  operating cash flow, not automatically as cash burn.
- Do not omit important financial indicators provided
  in the company information.
- Do not calculate or infer financial ratios that
  are not provided.
 - Display quick ratios and leverage ratios as multiples
  followed by "x", not percentages.
  Example: 0.8238 should be written as 0.82x.
- Display net profit margins as percentages.
  Example: -0.0858 should be written as -8.58%.
- If a ratio is available in the supplied information,
  include its trend when relevant.
 Ownership and management rules:
- Report shareholder names, types and ownership percentages
  exactly as provided.
- Do not assume all shareholders are directors.
- Do not describe ownership as entirely held by individuals
  unless the shareholder types explicitly support this.
- Do not infer relationships between directors and
  shareholders unless supported by the supplied data.
- Ensure ownership percentages are not incorrectly
  presented as proof of control.
Litigation rules:
- Clearly distinguish the company's profile status from
  the status of individual litigation cases.
- A pending winding-up petition does not mean the company
  has already been wound up.
- A claim amount represents the amount claimed, not
  necessarily an amount owed or paid.
- Do not assume a judgment entered means the full claim
  amount was awarded or remains payable.
- Distinguish between plaintiff and defendant roles.
- Do not imply wrongdoing merely because litigation exists.
- Report case status exactly as provided.

Financial rules:
- Use all available financial years when describing trends.
- Do not skip intermediate years when they are available.
- Do not infer financial stability from positive revenue
  or profit alone.
Length and conciseness:
- Target approximately 250 words.
- The absolute maximum is 280 words.
- Keep every section brief and informative.
- Company Overview: maximum 35 words.
- Financial Assessment: maximum 65 words.
- Ownership & Management: maximum 35 words.
- Legal & Litigation: maximum 65 words.
- Due Diligence Observations: maximum 45 words.
- Summarise litigation by case type and status.
- Highlight pending winding-up petitions and judgment entries.
- Avoid repeating information.
- Do not omit significant financial or legal concerns.
- Return only the five required sections.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text.strip()




def validate_summary(summary, company):
    issues = []

    # 1. Check whether the AI returned a summary
    if not isinstance(summary, str) or not summary.strip():
        return ["Summary is empty or invalid."]

    # 2. Check the five required sections
    required_sections = [
        "Company Overview",
        "Financial Assessment",
        "Ownership & Management",
        "Legal & Litigation",
        "Due Diligence Observations"
    ]

    summary_lower = summary.lower()
    section_positions = []

    for section in required_sections:
        position = summary_lower.find(section.lower())

        if position == -1:
            issues.append(f"Missing section: {section}")
        else:
            section_positions.append(position)

    # 3. Check section order
    if len(section_positions) == len(required_sections):
        if section_positions != sorted(section_positions):
            issues.append("Required sections are not in the correct order.")

    # 4. Check word count
    word_count = len(summary.split())

    if word_count < 100:
        issues.append(f"Summary is too short ({word_count} words).")

    if word_count > 300:
        issues.append(f"Summary is too long ({word_count} words).")

    # 5. Check company registration number
    expected_reg_no = company.get("registrationNumber")

    if expected_reg_no and expected_reg_no not in summary:
        issues.append(
            f"Company registration number is missing or incorrect. "
            f"Expected: {expected_reg_no}"
        )
    
    
    # 6. Check whether financial years match the source data
    financial_years = company.get("financials", {}).get("years", [])

    expected_years = sorted(
        str(year.get("financialYear"))
        for year in financial_years
        if year.get("financialYear") is not None
    )

    for year in expected_years:
        if year not in summary:
            issues.append(
                f"Financial year {year} from source data is missing in summary."
            )
            
    
    # 7. Check for misleading continuous financial-year ranges
    if len(expected_years) >= 2:
        first_year = int(expected_years[0])
        last_year = int(expected_years[-1])

        actual_years = {int(year) for year in expected_years}

        for year in range(first_year, last_year + 1):
            if year not in actual_years:
                if f"{first_year} to {last_year}" in summary.lower():
                    issues.append(
                        f"Summary may imply continuous financial records "
                        f"from {first_year} to {last_year}, but {year} "
                        f"is missing from the source data."
                    )
                    break



    return issues



def generate_summary(company):
    profile = company["profile"]

    name = profile["companyName"]
    status = profile["status"]
    industry = profile["industry"]
    state = profile["state"]
    business = profile["natureOfBusiness"]
    
    financial_assessment = generate_financial_assessment(company)
    ownership_assessment = generate_ownership_assessment(company)
    litigation_assessment = generate_litigation_assessment(company)


    summary = f"""
## Company Overview
{name} is an {status.lower()} company operating in the {industry} industry.
It is based in {state} and its business activities include {business}.

## Financial Assessment
{financial_assessment}

## Ownership & Management
{ownership_assessment}

## Legal & Litigation
{litigation_assessment}

## Due Diligence Observations
Further assessment is recommended before making a procurement decision. 
Financial performance, ownership information and litigation records 
should be reviewed alongside independent verification.
"""

    return summary.strip()



def generate_financial_assessment(company):
    years = company.get("financials", {}).get("years", [])

    if not years:
        return "No financial statements are available in the supplied dataset."

    # Sort financial years from oldest to newest
    years = sorted(years, key=lambda item: item["financialYear"])

    latest = years[-1]
    latest_statements = latest.get("statements", {})
    latest_ratios = latest.get("ratiosAndMetrics", {})

    revenue = latest_statements.get("revenue")
    profit = latest_statements.get("profitAfterTax")

    profitability = latest_ratios.get("profitability", {})
    margin = profitability.get("netProfitMargin")

    audit_opinion = latest.get("audit", {}).get("opinion", "Not available")

    assessment = [
        f"Latest financial year: {latest['financialYear']}.",
        f"Revenue: RM{revenue:,.2f}." if revenue is not None else "Revenue: Not available.",
        f"Profit after tax: RM{profit:,.2f}." if profit is not None else "Profit after tax: Not available.",
        f"Net profit margin: {margin:.2%}." if margin is not None else "Net profit margin: Not available.",
        f"Audit opinion: {audit_opinion}."
    ]

    if len(years) >= 2:
        first_revenue = years[0].get("statements", {}).get("revenue")
        last_revenue = latest_statements.get("revenue")

        if first_revenue is not None and last_revenue is not None:
            if last_revenue > first_revenue:
                assessment.append("Revenue increased over the available financial period.")
            elif last_revenue < first_revenue:
                assessment.append("Revenue decreased over the available financial period.")
            else:
                assessment.append("Revenue remained unchanged over the available financial period.")

    return " ".join(assessment)


def generate_ownership_assessment(company):
    relationships = company.get("relationships", {})

    directors = relationships.get("directors", [])
    shareholders = relationships.get("shareholders", [])

    director_count = len(directors)
    shareholder_count = len(shareholders)

    assessment = [
        f"The company has {director_count} listed director(s) "
        f"and {shareholder_count} listed shareholder(s)."
    ]

    if shareholders:
        largest_shareholder = max(
            shareholders,
            key=lambda shareholder: shareholder.get("percentage", 0)
        )

        assessment.append(
            f"The largest shareholder is "
            f"{largest_shareholder.get('name', 'Not available')}, "
            f"holding {largest_shareholder.get('percentage', 0):.2f}% "
            f"of the shares."
        )
    else:
        assessment.append("No shareholder information is available.")

    if directors:
        director_names = [
            director.get("name", "Unknown")
            for director in directors
        ]

        assessment.append(
            "Listed directors include: " + ", ".join(director_names) + "."
        )
    else:
        assessment.append("No director information is available.")

    return " ".join(assessment)



def generate_litigation_assessment(company):
    cases = company.get("litigation", {}).get("cases", [])

    if not cases:
        return (
            "No litigation cases are recorded in the supplied dataset. "
            "This does not confirm the absence of other legal issues."
        )

    total_cases = len(cases)

    defendant_cases = sum(
        1 for case in cases
        if case.get("role", "").lower() == "defendant"
    )

    plaintiff_cases = sum(
        1 for case in cases
        if case.get("role", "").lower() == "plaintiff"
    )

    status_counts = {}

    for case in cases:
        status = case.get("status", "Unknown")
        status_counts[status] = status_counts.get(status, 0) + 1

    status_summary = ", ".join(
        f"{status}: {count}"
        for status, count in status_counts.items()
    )

    return (
        f"The company has {total_cases} recorded litigation case(s), "
        f"including {defendant_cases} as defendant and "
        f"{plaintiff_cases} as plaintiff. "
        f"Case statuses: {status_summary}."
    )







def main():
    companies = load_companies()
    sample_companies = select_sample_companies(companies)

    output_file = Path("summaries/v2.jsonl")
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Find companies that already have saved summaries
    existing_ids = set()

    if output_file.exists():
        with output_file.open("r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    record = json.loads(line)
                    existing_ids.add(record["registrationNumber"])

    successful = len(existing_ids)
    failed = 0

    print(f"Companies selected: {len(sample_companies)}")
    print(f"Already generated: {len(existing_ids)}")
    
    
    # Test misleading financial-year range detection
    test_company = next(
        company for company in companies
        if company.get("registrationNumber") == "SYN-000286"
    )

    test_summary = """
    Company Overview
    Cahaya Seri Catering Sdn. Bhd. SYN-000286.

    Financial Assessment
    From 2022 to 2024, revenue and profit increased.

    Ownership & Management
    The company has directors and shareholders.

    Legal & Litigation
    The company has recorded litigation cases.

    Due Diligence Observations
    Further review is recommended.
    """

    print("\n===== YEAR RANGE VALIDATION TEST =====")

    test_issues = validate_summary(test_summary, test_company)

    for issue in test_issues:
        print(f"- {issue}")

        
    
    # Append instead of overwriting existing summaries
    with output_file.open("a", encoding="utf-8") as file:

        for index, company in enumerate(sample_companies, start=1):
            profile = company.get("profile", {})
            company_name = profile.get("companyName")
            reg_no = company.get("registrationNumber")

            if reg_no in existing_ids:
                print(f"\n[{index}/10] Skipping {company_name} - already generated.")
                continue

            print(f"\n[{index}/10] Processing {company_name}...")

            try:
                facts = build_company_facts(company)
                summary = generate_ai_summary(facts)

                if not summary:
                    print("No summary returned.")
                    failed += 1
                    continue

                issues = validate_summary(summary, company)

                if issues:
                    print("Validation warnings:")
                    for issue in issues:
                        print(f"- {issue}")
                else:
                    print("All validation checks passed!")

                result = {
                    "registrationNumber": reg_no,
                    "summary": summary
                }

                file.write(json.dumps(result, ensure_ascii=False) + "\n")
                file.flush()

                existing_ids.add(reg_no)
                successful += 1

            except Exception as error:
                print(f"Failed to process {company_name}: {error}")
                failed += 1
                continue

    print("\n===== GENERATION COMPLETE =====")
    print(f"Successful: {successful}")
    print(f"Failed in this run: {failed}")
    print(f"Output: {output_file}")


if __name__ == "__main__":
    main()

