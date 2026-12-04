from pydantic import BaseModel
from typing import List

# What the user sends TO our API
class AnalyzeRequest(BaseModel):
    resume: str
    job_description: str

# What our API sends BACK
class AnalyzeResponse(BaseModel):
    match_score: int
    matched_skills: List[str]
    missing_skills: List[str]
    recommendation: str