# Credibility scoring API route
# This module handles HTTP endpoints for calculating credibility scores of claims and sources

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.scoring_model import calculate_credibility_score

router = APIRouter()

class ScoringInput(BaseModel):
    """Request model for scoring input"""
    claim: str
    sources: list

class ScoringResponse(BaseModel):
    """Response model for scoring results"""
    score: float
    confidence: float
    explanation: str

@router.post("/score", response_model=ScoringResponse)
async def score_credibility(input_data: ScoringInput):
    """
    Calculate credibility score for a claim based on retrieved sources
    Returns score, confidence level, and explanation
    """
    try:
        result = calculate_credibility_score(input_data.claim, input_data.sources)
        return ScoringResponse(
            score=result["score"],
            confidence=result["confidence"],
            explanation=result["explanation"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


