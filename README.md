# Resume Matcher API

A REST API that analyzes how well a resume matches a job description using AI (Claude by Anthropic).

## What it does

Send a resume and job description → get back:
- A **match score** (0–100)
- **Matched skills** present in both
- **Missing skills** the job requires but the resume lacks
- A plain English **recommendation**

## Tech Stack

- Python 3.13
- FastAPI
- Anthropic Claude API (claude-haiku-4-5)
- Pydantic

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/Vidya2606/resume-matcher.git
cd resume-matcher
```

**2. Create a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your API key**

Create a `.env` file:
```
ANTHROPIC_API_KEY=your-key-here
```

Get a key at: https://console.anthropic.com

**5. Run the server**
```bash
uvicorn main:app --reload
```

## Usage

Open `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

Or use curl:
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Your resume text here",
    "job_description": "Job description text here"
  }'
```

## Example Response

```json
{
  "match_score": 60,
  "matched_skills": ["REST APIs", "PostgreSQL", "Kubernetes", "microservices"],
  "missing_skills": ["Python", "FastAPI", "AWS", "Go", "Terraform"],
  "recommendation": "The candidate has solid backend fundamentals but lacks the required Python and FastAPI skills core to this role."
}
```