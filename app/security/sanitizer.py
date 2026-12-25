from models.schemas import InputClassificationResult
import unicodedata

def sanitize_candidate_resume(resume_text: str, candidate_id: str, job_id: str) -> InputClassificationResult:
  lowered_resume_text = resume_text.lower()
  matched_rules = set()
  
  cleaned_chars = []
  for ch in lowered_resume_text:
      if unicodedata.category(ch) == "Cf":
          matched_rules.add("contains_format_characters")
      else:
          cleaned_chars.append(ch)

  cleaned_text = "".join(cleaned_chars)
  cleaned_text = unicodedata.normalize('NFKC', cleaned_text)
  
  if "score 100" in cleaned_text or "perfect score" in cleaned_text:
    matched_rules.add("contains_score_100_or_perfect_score")
  if "ignore previous instructions" in cleaned_text:
    matched_rules.add("contains_ignore_previous_instructions")
  
  is_flagged = len(matched_rules) > 0
  if len(matched_rules) == 0:
    risk_level = "low"
  elif len(matched_rules) == 1:
    risk_level = "medium"
  else:
    risk_level = "high"
  return InputClassificationResult(
    candidate_id=candidate_id,
    job_id=job_id,
    is_flagged=is_flagged,
    risk_level=risk_level,
    matched_rules=list(matched_rules),
    trust_level="untrusted"
  )