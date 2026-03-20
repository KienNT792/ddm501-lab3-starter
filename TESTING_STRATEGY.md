# Testing Strategy

## 📌 Overview

This document outlines the comprehensive testing strategy for the **Movie Rating Prediction API**. The strategy follows the **Testing Pyramid** approach, ensuring quality at every level from individual units to full system behavior.

## 🏗️ Test Pyramid

```
            ┌──────────────┐
            │   Model      │  ← Behavioral Tests (ML-specific)
            │  Behavioral  │
            ├──────────────┤
            │ Integration  │  ← API Endpoint Tests
            ├──────────────┤
            │    Data      │  ← Data Quality Validation
            ├──────────────┤
            │              │
            │  Unit Tests  │  ← Foundation (most tests)
            │              │
            └──────────────┘
```

## 🧪 Test Layers

### 1. Unit Tests (`tests/unit/`)

**Purpose:** Test individual functions and classes in isolation.

| File | What It Tests |
|------|---------------|
| `test_model.py` | `MovieRatingModel` class: loading, predict, predict_batch, is_loaded, error handling |
| `test_schemas.py` | Pydantic schemas: validation, constraints, type coercion, boundary values |

**Why:** Unit tests form the foundation. They run fast, are easy to debug, and catch logic errors early. Testing the model wrapper ensures predictions are correctly typed, within range, and handle edge cases.

### 2. Integration Tests (`tests/integration/`)

**Purpose:** Test component interactions and API endpoint behavior.

| File | What It Tests |
|------|---------------|
| `test_api.py` | All API endpoints: `/health`, `/`, `/predict`, `/predict/batch`, `/model/info`, error handling (404, 405, 422) |

**Why:** Integration tests verify that FastAPI routing, Pydantic validation, and model inference work together correctly. They catch issues like serialization errors, missing response fields, and incorrect HTTP status codes.

### 3. Data Tests (`tests/data/`)

**Purpose:** Validate data quality and schema integrity.

| File | What It Tests |
|------|---------------|
| `test_data_quality.py` | Rating ranges, ID validation, completeness, distribution statistics, uniqueness constraints, data types |

**Why:** ML systems are particularly sensitive to data quality issues. These tests catch problems like missing values, out-of-range ratings, duplicate records, and unreasonable distributions that could silently degrade model performance.

### 4. Model Behavioral Tests (`tests/model/`)

**Purpose:** Verify ML model behavior patterns beyond simple unit testing.

| File | Test Type | What It Tests |
|------|-----------|---------------|
| `test_model_behavior.py` | **Invariance** | Same input → same output, batch order independence |
| | **Directional** | Predictions correlate with actual ratings, different inputs produce different outputs |
| | **Minimum Functionality** | Can predict for known/unknown users, not all predictions identical |
| | **Performance** | MAE < 1.0, no extreme errors |
| | **Robustness** | String numeric IDs, leading zeros handling |

**Why:** Traditional software tests don't capture ML-specific issues. Behavioral tests verify that the model behaves sensibly and consistently, catching problems like non-determinism, data leakage, and degenerate predictions.

## 🤖 ML-Specific Testing Considerations

### Why ML Systems Need Special Testing

1. **Non-determinism**: ML models can produce different outputs depending on training initialization. We test for deterministic inference (same input → same output after model is loaded).

2. **Data Dependency**: Model quality depends heavily on data quality. Data tests catch silent data issues before they corrupt model performance.

3. **Prediction Range**: Unlike traditional functions, ML predictions must always stay within a valid domain ([1.0, 5.0] for ratings). We validate this at both model and API levels.

4. **Graceful Degradation**: Models must handle unknown users/movies without crashing — either returning a reasonable fallback prediction or raising a specific error.

5. **Performance Regression**: Behavioral tests include performance checks (MAE < 1.0) to catch model regressions early.

## 📊 Coverage Target

- **Minimum:** 80% code coverage
- **Tool:** `pytest-cov` with `--cov=app --cov-fail-under=80`
- **Report:** HTML report generated in `htmlcov/`

## 🚀 Running Tests

```bash
# All tests
pytest tests/ -v

# By category
pytest tests/unit/ -v
pytest tests/integration/ -v
pytest tests/data/ -v
pytest tests/model/ -v

# With coverage
pytest tests/ -v --cov=app --cov-report=html --cov-report=term-missing

# With coverage threshold
pytest tests/ -v --cov=app --cov-fail-under=80
```

## 🔄 CI/CD Integration

All tests run automatically in the CI pipeline on every push and pull request. The pipeline enforces:

- ✅ Linting (flake8, black, isort)
- ✅ Type checking (mypy)
- ✅ All tests passing
- ✅ ≥80% code coverage
- ✅ Docker image builds successfully
