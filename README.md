# CiteMe Project

An automated citation and fact-checking system that extracts claims from text, retrieves relevant sources, and scores their credibility using advanced NLP techniques.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Development](#development)
- [Team Members](#team-members)
- [License](#license)

## 🎯 Overview

CiteMe is a comprehensive system designed to help users verify claims and find credible sources automatically. The system uses natural language processing (NLP) to extract claims from text, searches for relevant sources using multiple search engines, and provides credibility scores based on source quality and relevance.

## ✨ Features

- **Claim Extraction**: Automatically identifies factual claims, opinions, and statements from text using ClaimBERT model
- **Entity Recognition**: Extracts named entities (people, places, organizations) using spaCy
- **Source Retrieval**: Searches for relevant sources using Google and Bing search APIs
- **Credibility Scoring**: Calculates credibility scores based on source quality, relevance, and domain authority
- **Modern UI**: Beautiful and intuitive React-based frontend with Tailwind CSS
- **RESTful API**: FastAPI-based backend with comprehensive endpoints

## 🛠 Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **spaCy**: Advanced NLP library for entity extraction
- **Transformers**: Hugging Face transformers for ClaimBERT model
- **PyTorch**: Deep learning framework
- **Requests**: HTTP library for API calls

### Frontend
- **React**: Modern JavaScript library for building user interfaces
- **Tailwind CSS**: Utility-first CSS framework
- **Vite**: Fast build tool and dev server
- **Axios**: HTTP client for API requests

### DevOps
- **GitLab CI/CD**: Continuous integration and deployment
- **Docker**: Containerization (optional)

## 📁 Project Structure

```
CiteMe-Project/
├── backend/                 # Backend + NLP modules
│   ├── app/
│   │   ├── main.py         # FastAPI main application
│   │   ├── routes/         # API endpoints
│   │   │   ├── extraction.py
│   │   │   ├── retrieval.py
│   │   │   └── scoring.py
│   │   ├── services/       # Core business logic
│   │   │   ├── nlp_pipeline.py
│   │   │   ├── retrieval_api.py
│   │   │   └── scoring_model.py
│   │   ├── tests/          # Unit tests
│   │   └── utils/          # Utility functions
│   └── notebooks/          # Jupyter notebooks for experiments
│
├── frontend/               # Frontend application
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── assets/        # Static assets
│   │   └── styles/        # Tailwind styles
│   └── public/              # Public files
│
├── data/                  # Data files
│   ├── sample_texts/      # Test texts
│   ├── example_outputs/   # Example JSON outputs
│   └── datasets/          # Training datasets
│
└── docs/                  # Documentation
    ├── architecture_diagram.png
    ├── meeting_notes/
    ├── eoi/
    └── ppt/
```

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn
- Google Custom Search API key (optional)
- Bing Search API key (optional)

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project.git
   cd CiteMe-Project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy model**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Set up environment variables**
   ```bash
   # Create .env file in backend directory
   GOOGLE_API_KEY=your_google_api_key
   GOOGLE_SEARCH_ENGINE_ID=your_search_engine_id
   BING_API_KEY=your_bing_api_key
   ```

6. **Run the backend**
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Run the development server**
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## 💻 Usage

### API Endpoints

#### Extract Claims and Entities
```bash
POST /api/extraction/extract
Content-Type: application/json

{
  "text": "The Earth revolves around the Sun."
}
```

#### Search for Sources
```bash
POST /api/retrieval/search
Content-Type: application/json

{
  "query": "Earth revolves around Sun",
  "max_results": 10
}
```

#### Score Credibility
```bash
POST /api/scoring/score
Content-Type: application/json

{
  "claim": "The Earth revolves around the Sun.",
  "sources": [...]
}
```

### Frontend Usage

1. Open the application in your browser
2. Paste or type the text you want to verify
3. Click "Extract Claims" to identify claims
4. Click "Search Sources" to find relevant sources
5. View credibility scores and explanations

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔧 Development

### Running Tests

**Backend Tests**
```bash
cd backend
pytest app/tests/
```

**Frontend Tests**
```bash
cd frontend
npm test
```

### Code Style

- Backend: Follow PEP 8 style guide
- Frontend: Use ESLint and Prettier

## 👥 Team Members

- **Technical Core Group**: Backend + NLP modules development
- **UI/UX Group**: Frontend development and user experience design

## 📝 License

This project is part of COMP2002 course at the University of Nottingham.

## 🤝 Contributing

This is a course project. For contributions, please contact the project maintainers.

## 📧 Contact

For questions or issues, please contact the development team.

---

**Note**: This project is under active development. Some features may be incomplete or subject to change.
