import json
import os
from fastapi import FastAPI, HTTPException
import anthropic
from dotenv import load_dotenv
from models import AnalyzeRequest, AnalyzeResponse
from prompt import build_prompt

# Load the API key from .env file
load_dotenv()

# Create the FastAPI app
app = FastAPI(title="Resume Matcher API")

# Create the Anthropic client
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest):
    # Build the prompt using our template
    prompt = build_prompt(request.resume, request.job_description)

    # Call the Anthropic API
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    # Extract the text response
    raw_text = response.content[0].text

    # Strip markdown code fences if the LLM wrapped the JSON
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
        cleaned = cleaned.strip()

    # Parse the JSON the LLM returned
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail=f"LLM returned invalid JSON: {raw_text}")

    return AnalyzeResponse(**parsed)