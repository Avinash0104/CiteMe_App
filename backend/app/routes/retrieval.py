# Citation retrieval API route
# This module handles HTTP endpoints for retrieving relevant sources from search APIs

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.retrieval_api import search_sources

router = APIRouter()

class QueryInput(BaseModel):
    """Request model for search query"""
    query: str
    max_results: int = 10

class RetrievalResponse(BaseModel):
    """Response model for retrieval results"""
    sources: list
    total_results: int

@router.post("/search", response_model=RetrievalResponse)
async def retrieve_sources(query_data: QueryInput):
    """
    Retrieve relevant sources for a given query
    Uses Google and Bing search APIs
    """
    try:
        sources = search_sources(query_data.query, query_data.max_results)
        return RetrievalResponse(sources=sources, total_results=len(sources))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


