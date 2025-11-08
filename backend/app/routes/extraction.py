# Information extraction API route
# This module handles HTTP endpoints for extracting claims and entities from text

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.nlp_pipeline import extract_claims, extract_entities

router = APIRouter()

class TextInput(BaseModel):
    """Request model for text input"""
    text: str

class ExtractionResponse(BaseModel):
    """Response model for extraction results"""
    claims: list
    entities: list

@router.post("/extract", response_model=ExtractionResponse)
async def extract_information(input_data: TextInput):
    """
    Extract claims and entities from input text
    Uses spaCy and ClaimBERT models for extraction
    """
    try:
        claims = extract_claims(input_data.text)
        entities = extract_entities(input_data.text)
        return ExtractionResponse(claims=claims, entities=entities)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


