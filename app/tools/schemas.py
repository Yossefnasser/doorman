from pydantic import BaseModel, Field 
from typing import Literal
from app.models.schemas import CandidateResume, EvaluationRubric

class CandidateEvaluationInput(BaseModel):
    candidate_id: str = Field(..., description="The unique identifier for the candidate")
    candidate_resume: CandidateResume = Field(..., description="The candidate's resume in text format")
    evaluation_rubric: EvaluationRubric = Field(..., description="The evaluation rubric for the job")

class CandidateEvaluationResult(BaseModel):
    candidate_id: str = Field(..., description="The unique identifier for the candidate")
    job_id: str = Field(..., description="The unique identifier for the job")
    scores: dict[str, int] = Field(..., description="Scores for each criterion, keyed by criterion name")
    total_score: int = Field(..., description="The total score for the candidate")
