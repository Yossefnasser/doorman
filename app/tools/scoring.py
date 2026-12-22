from pydantic import BaseModel, ValidationError

def save_draft_score(
  candidate_id:str,
  candidate_score:int,
  explaination:str
  ):
  if not candidate_id :
    raise ValueError("candidate id is empty")
  if candidate_score < 0 or candidate_score > 100:
    raise ValueError("candidate score must be between 0 and 100")
  
  