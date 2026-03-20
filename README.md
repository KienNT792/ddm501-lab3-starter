# 🎬 Movie Rating Prediction API

> A production-ready ML-powered API for predicting movie ratings using collaborative filtering (SVD).

**Course:** DDM501 - AI in Production: From Models to Systems
**Lab:** Lab 3 — Testing & CI/CD

[![CI Pipeline](https://github.com/[your-username]/ddm501-lab3-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/[your-username]/ddm501-lab3-starter/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/[your-username]/ddm501-lab3-starter/badge.svg)](https://codecov.io/gh/[your-username]/ddm501-lab3-starter)

---

## 📌 Project Overview

This project implements a **Movie Rating Prediction System** using:

- **FastAPI** — High-performance API framework
- **SVD (Singular Value Decomposition)** — Collaborative filtering model from the `scikit-surprise` library
- **MovieLens 100K** — Training dataset with 100,000 ratings

The system predicts how a user would rate a movie they haven't seen yet, based on historical rating patterns.

## 🏗️ Project Structure

```
ddm501-lab3-starter/
├── app/
│   ├── __init__.py             # Package init
│   ├── main.py                 # FastAPI application & endpoints
│   ├── model.py                # MovieRatingModel wrapper class
│   ├── schemas.py              # Pydantic request/response schemas
│   └── config.py               # Configuration settings
├── tests/
│   ├── conftest.py             # Shared pytest fixtures
│   ├── unit/                   # Unit tests (model, schemas)
│   ├── integration/            # API endpoint tests
│   ├── data/                   # Data quality validation tests
│   └── model/                  # Model behavioral tests
├── .github/workflows/
│   ├── ci.yml                  # CI pipeline (lint, test, build)
│   ├── cd.yml                  # CD pipeline (Docker push, deploy)
│   └── model_validation.yml    # Model validation pipeline
├── scripts/
│   └── train_model.py          # Model training script
├── models/                     # Saved model files (.pkl)
├── .pre-commit-config.yaml     # Pre-commit hooks config
├── pyproject.toml              # Project & tool configuration
├── Dockerfile                  # Docker image definition
├── TESTING_STRATEGY.md         # Testing strategy documentation
├── requirements.txt            # Production dependencies
└── requirements-dev.txt        # Development dependencies
```

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/[your-repo]/ddm501-lab3-starter.git
cd ddm501-lab3-starter

# Create virtual environment
python -m venv venv
source venv/bin/activate     # Linux/Mac
# venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 2. Train Model

```bash
python scripts/train_model.py
```

### 3. Run the API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API documentation available at: `http://localhost:8000/docs`

### 4. Run Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=app --cov-report=html --cov-report=term-missing

# Run specific category
pytest tests/unit/ -v
pytest tests/integration/ -v
pytest tests/data/ -v
pytest tests/model/ -v
```

### 5. Code Quality

```bash
# Install pre-commit hooks
pre-commit install

# Run all checks
pre-commit run --all-files

# Individual tools
black app/ tests/
flake8 app/ tests/ --max-line-length=100
mypy app/
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API information |
| `GET` | `/health` | Health check (model status) |
| `POST` | `/predict` | Single rating prediction |
| `POST` | `/predict/batch` | Batch rating predictions |
| `GET` | `/model/info` | Model metadata |

### Example: Single Prediction

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"user_id": "196", "movie_id": "242"}'
```

Response:
```json
{
  "user_id": "196",
  "movie_id": "242",
  "predicted_rating": 3.48,
  "model_version": "1.0.0"
}
```

### Example: Batch Prediction

```bash
curl -X POST http://localhost:8000/predict/batch \
  -H "Content-Type: application/json" \
  -d '{
    "predictions": [
      {"user_id": "196", "movie_id": "242"},
      {"user_id": "186", "movie_id": "302"}
    ]
  }'
```

## 🧪 Testing Strategy

See [TESTING_STRATEGY.md](TESTING_STRATEGY.md) for the full testing strategy documentation.

**Test Pyramid:**
- **Unit Tests** — Model class, Pydantic schemas
- **Integration Tests** — API endpoints, error handling
- **Data Tests** — Data quality validation, distribution checks
- **Model Behavioral Tests** — Invariance, directional, minimum functionality

## 🔄 CI/CD Pipelines

### CI Pipeline (`.github/workflows/ci.yml`)
- **Lint:** flake8, black, isort
- **Type Check:** mypy
- **Test:** pytest with ≥80% coverage
- **Build:** Docker image verification

### CD Pipeline (`.github/workflows/cd.yml`)
- **Trigger:** Version tags (`v*`)
- **Build & Push:** Docker image to Docker Hub
- **Deploy:** Staging → Production

### Model Validation (`.github/workflows/model_validation.yml`)
- **Trigger:** Changes to `models/`, `scripts/`, `app/model.py`
- **Validate:** Model loading, predictions, performance check

## 🐳 Docker

```bash
# Build
docker build -t movie-rating-api .

# Run
docker run -p 8000:8000 movie-rating-api

# Health check
curl http://localhost:8000/health
```

## 📄 License

MIT License — For educational purposes only.
