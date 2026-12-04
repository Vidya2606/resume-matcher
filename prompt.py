def build_prompt(resume: str, job_description: str) -> str:
    return f"""
You are an expert technical recruiter and career coach.

Given the resume and job description below, analyze how well the candidate fits the role.

Return your response as valid JSON only — no explanation, no markdown, just raw JSON.

The JSON must have exactly these fields:
- "match_score": a number from 0 to 100 indicating how well the resume matches the job
- "matched_skills": a list of skills/technologies present in both the resume and job description
- "missing_skills": a list of skills/technologies the job requires but the resume lacks
- "recommendation": a 2-sentence plain English summary of the candidate's fit

RESUME:
{resume}

JOB DESCRIPTION:
{job_description}

Return only valid JSON. Example format:
{{
  "match_score": 75,
  "matched_skills": ["Python", "REST APIs", "Docker"],
  "missing_skills": ["Kubernetes", "Terraform"],
  "recommendation": "The candidate has strong backend experience but lacks infrastructure skills. They would be a good fit with some upskilling in DevOps tooling."
}}
"""