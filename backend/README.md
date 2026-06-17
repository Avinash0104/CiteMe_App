# Evidence Retrieval + Scoring

This folder contains the backend for a fact-checking pipeline. It uses the Tavily API for web-based evidence retrieval and the Groq API (or local Ollama) for LLM-based scoring. The pipeline is served via a FastAPI application that integrates NLP-based sentence segmentation from the Information Extraction service.

## Core Modules

### `retrieval.py`
Web-based evidence retrieval using Tavily Search API.
- Searches the web for evidence supporting/contradicting claims
- Returns top 5 relevant sources with titles, URLs, and content snippets
- Uses advanced search depth for comprehensive results
- Truncates long content to 600 characters for efficient processing

**Main Functions:**
- `retrieve_references(claims: List[str]) -> Dict[str, List[Reference]]` — Async function to retrieve and rank evidence for multiple claims
- `retrieve_references_sync(claims: List[str]) -> Dict[str, List[Reference]]` — Synchronous wrapper for scripts/tests
- `calculate_evidence_weight(url, title) -> float` — Scores source credibility 0.0–1.0 based on domain reputation
- `calculate_semantic_relevance(claim, snippet) -> float` — Cosine similarity score 0.0–1.0 between claim and evidence
- `enforce_source_diversity(references, max_per_domain) -> List[Reference]` — Limits references per domain to avoid over-reliance on one source

Each `Reference` includes `title`, `url`, `snippet`, `weight` (combined score), `semantic_score`, and `domain_score`.

**Requirements:** `TAVILY_API_KEY` environment variable (get free key at https://tavily.com)

### `scoring.py`
LLM-based fact-checking that analyzes claims against retrieved evidence.
- Uses Groq API (team testing) or local Ollama (default) for LLM inference
- Provides verdict (True/False/Uncertain), truth score (0.00-1.00), and reasoning
- Truth score scale: 0.00-0.50 = False, 0.50 = Uncertain, 0.50-1.00 = True
- Limits evidence to 5 pieces and 400 characters each for optimal LLM performance

**Main Functions:**
- `check_claim(claim: str, references: List[Dict]) -> Dict` — Analyzes a claim against evidence; returns `verdict`, `truth_score`, `llm_score`, `quality_factor`, and `reasoning`
- `analyze_evidence_reliability(references, claim) -> Dict` — Counts unique high-quality sources and returns a reliability multiplier
- `groq_analyze(prompt: str, system_message: str) -> str` — Groq API LLM inference (requires `GROQ_API_KEY`)
- `local_analyze(prompt: str, system_message: str) -> str` — Local Ollama inference (requires Ollama running with llama3.1:8b)

**Requirements:** 
- Either `GROQ_API_KEY` environment variable OR
- Local Ollama server running with `llama3.1:8b` model

### `main.py`
FastAPI application providing REST API endpoints for the full fact-checking pipeline.

**Endpoints:**
- `GET /` — Health check endpoint
- `POST /retrieve-references` — Main fact-checking endpoint
  - Accepts: `{"text": "Input text with one or more sentences"}`
  - Segments the text using the NLP service, identifies factual claims, retrieves evidence, and scores each claim
  - Returns: `is_claim`, `verdict`, `truth_score`, `reasoning`, and `references` for each sentence
- `POST /crawler` — Web scraper endpoint
  - Accepts: `{"url": "https://..."}`
  - Returns: `title`, `content`, `author`, `date`, `rule_used`, `success`

**Run server:**
```powershell
cd "CiteMe Application/backend"
uvicorn main:app --reload
```

### `cli.py`
Command-line interface for testing single claims.

**Usage:**
```powershell
python cli.py "The Earth is round"
```

**Output includes:**
- Claim text
- Verdict (True/False/Uncertain)
- Truth Score (0.00-1.00)
- Reasoning
- Evidence sources with titles, URLs, and snippets

### `test_all.py`
Comprehensive unit tests for all modules.

**Run tests:**
```powershell
cd "CiteMe Application/backend"
python services/Evidence_Retrieval/test_all.py
```

**Test coverage:**
- `TestRetrieval` — `retrieve_references`, `calculate_evidence_weight`, `calculate_semantic_relevance`, `enforce_source_diversity`
- `TestScoring` — `check_claim`, `analyze_evidence_reliability`, `groq_analyze`, `local_analyze`
- `TestMain` — FastAPI endpoints (`/`, `/retrieve-references`)
- `TestCLI` — `run_once` function
- `TestIntegration` — full retrieval → scoring pipeline

## Setup

1. **Install dependencies:**
```powershell
pip install -r requirements.txt
```

2. **Set up Tavily API:**
```powershell
$env:TAVILY_API_KEY = "your-api-key-here"
```

3. **Choose LLM provider:**

**Option A: Local Ollama (recommended)**
```powershell
# Install Ollama from https://ollama.com
ollama serve
ollama pull llama3.1:8b
```

**Option B: Groq API (team testing)**
```powershell
$env:GROQ_API_KEY = "your-groq-api-key"
```

## Quick Start

**CLI Example:**
```powershell
python cli.py "Apples are red"
```

**API Example:**
```powershell
# Start server
uvicorn main:app --reload

# In another terminal
curl -X POST "http://localhost:8000/retrieve-references" -H "Content-Type: application/json" -d '{"text": "The Earth is round. Apples are blue."}'
```

## Truth Score Scale

- **0.90-1.00**: Definitely True (strong supporting evidence)
- **0.70-0.89**: Mostly True (good supporting evidence)
- **0.51-0.69**: Somewhat True (weak/mixed evidence leans true)
- **0.50**: Uncertain (insufficient/balanced evidence)
- **0.31-0.49**: Somewhat False (weak/mixed evidence leans false)
- **0.10-0.30**: Mostly False (good contradicting evidence)
- **0.00-0.09**: Definitely False (strong contradicting evidence)
