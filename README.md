# AI-Powered Company Intelligence & Summarisation

An AI-powered company summarisation system built with Python and Google Gemini. It transforms structured company records into concise due diligence summaries covering company profiles, financial performance, ownership and management, and litigation history.

## Project Overview

The project explores how Generative AI can help procurement teams review company information more efficiently.

Rather than reading lengthy company records individually, users can refer to generated summaries to identify important information and areas that may require further investigation.

The system is designed to support due diligence, not to make automated decisions about a company's suitability or trustworthiness.

## Key Features

- **Company Profile Analysis** – Extracts company background, registration details, industry and business activities.
- **Financial Analysis** – Highlights revenue, profitability, liquidity, cash flow and financial trends.
- **Ownership & Management Analysis** – Summarises directors and shareholders.
- **Litigation Analysis** – Identifies case types, company roles and case statuses.
- **AI-Powered Summarisation** – Uses Google Gemini to turn structured facts into readable summaries.
- **Automated Validation** – Checks required sections, word count, registration numbers and financial-year consistency.

## System Workflow

1. Load company records from `data/companies.jsonl`.
2. Extract relevant information and calculate or organise verified facts using Python.
3. Send structured facts to Google Gemini.
4. Generate a summary using a defined prompt and reporting structure.
5. Validate the generated summary.
6. Save the output in `summaries/` as JSONL files.
7. View and compare summaries using the provided web viewer.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data extraction, processing and validation |
| Google Gemini API | AI-powered text generation |
| Google Gen AI SDK | API integration |
| JSONL | Input and output data format |
| uv | Python dependency management |
| FastAPI | Provided company summary viewer |
| Docker | Running the viewer |

## Project Structure

```text
company-intelligence/
├── app/                     # Company summary viewer
├── data/                    # Company dataset
├── summaries/               # Generated summary versions
├── generate_summaries.py    # Summary generation pipeline
├── CASE_STUDY.md            # Project methodology and evaluation
├── pyproject.toml           # Project dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14
- uv
- Docker

### Installation

Clone the repository:

```bash
git clone https://github.com/Ainazifah/company-intelligence.git
cd company-intelligence
```

Install dependencies:

```bash
uv sync
```

Configure your Gemini API key in a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Generate summaries:

```bash
uv run python generate_summaries.py
```

Start the company summary viewer:

```bash
just up
```

Open `http://localhost:8000` in your browser.

## Dataset & Scope

The project uses a provided dataset of 50 synthetic company records.

For this implementation, 10 companies were selected for summary generation. The generated outputs are saved in `summaries/`.

All company information, financial figures and litigation records are synthetic and intended for assessment purposes only.

## Limitations & Future Improvements

- Expand summary generation to cover all 50 companies.
- Improve automated validation to detect unsupported or inaccurate AI-generated claims.
- Introduce structured evaluation using manually reviewed reference summaries.
- Improve handling of missing financial information and irregular reporting periods.
- Explore more consistent output formatting and model comparisons.

## Author

**Nur Ain Nazifah**

Software Engineering Graduate | Interested in Data Science, AI and Generative AI.

