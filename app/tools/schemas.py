from pydantic import BaseModel, Field

class CandidateResume(BaseModel):
    candidate_id: str = Field(..., description="The unique identifier for the candidate")
    skills: list[str] = Field(..., description="A list of skills possessed by the candidate")
    experience: str = Field(..., description="The candidate's work experience")
    education: str = Field(..., description="The candidate's education")
    contact_info: str = Field(..., description="The candidate's contact information")
    resume_text: str = Field(..., description="The candidate's resume in text format")

class Criterion(BaseModel):
    name: str = Field(..., description="Skill or requirement to evaluate (e.g., 'Python Experience')")
    description: str = Field(..., description="What good vs. poor performance looks like for this criterion")
    weight: float = Field(default=1.0, gt=0, description="Relative importance weight of this criterion")
    is_required: bool = Field(default=False, description="True if failing this criterion is a dealbreaker")


class EvaluationRubric(BaseModel):
    job_id: str = Field(..., description="The unique identifier for the job")
    job_title: str = Field(..., description="The title of the job")
    job_description: str = Field(..., description="The job description")
    min_score: int = Field(default=1, description="Lowest possible score per criterion")
    max_score: int = Field(default=5, description="Highest possible score per criterion")
    criteria: list[Criterion] = Field(..., min_length=1, description="List of criteria used to grade the candidate")

class CandidateEvaluationInput(BaseModel):
    candidate_id: str = Field(..., description="The unique identifier for the candidate")
    candidate_resume: CandidateResume = Field(..., description="The candidate's resume in text format")
    evaluation_rubric: EvaluationRubric = Field(..., description="The evaluation rubric for the job")

class CandidateEValuationOutput(BaseModel):
    