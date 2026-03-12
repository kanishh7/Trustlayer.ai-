from pydantic import BaseModel
from typing import List, Optional

class EvaluationRequest(BaseModel):
    prompt: str
    output: str
    sources: Optional[List[str]] = None


class EvaluationResponse(BaseModel):
    hallucination_score: float
    grounding_score: float
    stability_score: float
    confidence_score: float
    risk_level: str