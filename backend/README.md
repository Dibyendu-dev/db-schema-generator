# Backend - DB Schema Generator

Production-grade FastAPI backend with LangGraph orchestration for AI-powered database schema generation.

## Features

- 🚀 **FastAPI** - Modern, fast web framework
- 🤖 **LangGraph** - Graph-based workflow orchestration
- 🔗 **LangChain** - LLM integration and prompting
- 📊 **Multi-Agent System** - Generator + 3 specialized reviewers
- 🔄 **Iterative Refinement** - Schema improvement loop
- ✅ **Schema Validation** - SQLite validation
- 🔐 **CORS Enabled** - Frontend integration
- 📝 **Type-Safe** - Pydantic models for all requests/responses

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py           # API endpoints
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── generator.py        # Schema generator agent
│   │   ├── reviewers.py        # Reviewer agents factory
│   │   └── orchestrator.py     # LangGraph workflow
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py           # Configuration management
│   │   └── constants.py        # Constants & prompts
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── models.py           # Pydantic models
│   ├── utils/
│   │   ├── __init__.py
│   │   └── validators.py       # Schema validation
│   └── __init__.py
├── main.py                      # Application entry point
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

### Prerequisites

- Python 3.10+
- pip or poetry

### Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Create `.env` from `.env.example`:

```bash
cp .env.example .env
```

Update with your settings:

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4o-mini
MAX_ITERATIONS=3
SCORE_THRESHOLD=8.5
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

## Running the Server

```bash
python main.py
```

Server runs at `http://localhost:8000`

- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Generate Schema

**POST** `/run`

Generate a database schema from user input.

Request:
```json
{
  "input": "An e-commerce platform with users, products, orders, and payments"
}
```

Response:
```json
{
  "schema": "CREATE TABLE users (...)",
  "feedback": "Consider adding indexes on foreign keys...",
  "score": 8.5
}
```

### Health Check

**GET** `/health`

```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

## Workflow Architecture

### LangGraph Orchestration

The system follows this workflow:

```
generate → review (parallel) → aggregate → decide → [continue|end]
  ↑                                           ↓
  └───────────────────────────────────────────┘
```

### Agents

1. **Generator** - Creates SQL schemas based on user input and feedback
2. **Design Reviewer** - Checks normalization and structure
3. **Performance Reviewer** - Evaluates indexing and optimization
4. **Security Reviewer** - Validates PII handling and security

### Iterative Refinement

- Stops when score ≥ 8.5 or max iterations reached
- Each iteration incorporates reviewer feedback
- Validation ensures SQL correctness

## Configuration Options

### `app/core/config.py`

- **MAX_ITERATIONS** - Maximum refinement loops (default: 3)
- **SCORE_THRESHOLD** - Target quality score (default: 8.5)
- **OPENAI_MODEL** - LLM model (default: gpt-4o-mini)
- **OPENAI_TEMPERATURE** - LLM temperature (default: 0)

### `app/core/constants.py`

- **REVIEWERS_CONFIG** - Reviewer roles and focus areas
- **GENERATOR_SYSTEM_PROMPT** - Generator instructions
- **REVIEWER_SYSTEM_PROMPT_TEMPLATE** - Reviewer instructions

## Schema Validation

Uses SQLite in-memory database to validate generated schemas:

```python
from app.utils.validators import validate_schema

is_valid, error = validate_schema(sql_string)
```

## Extending the System

### Add a New Reviewer

1. Update `REVIEWERS_CONFIG` in `app/core/constants.py`
2. Add role and focus area
3. Factory automatically creates the reviewer

### Add a New API Endpoint

1. Create function in `app/api/routes.py`
2. Decorate with `@router.get()`, `@router.post()`, etc.
3. Use Pydantic models for validation

### Customize Prompts

Edit system prompts in `app/core/constants.py`:
- `GENERATOR_SYSTEM_PROMPT`
- `REVIEWER_SYSTEM_PROMPT_TEMPLATE`

## Error Handling

- **400** - Bad request (empty input)
- **500** - Server error (LLM failure, validation error)

## Performance Tips

- Use `gpt-4o-mini` for cost efficiency
- Adjust `MAX_ITERATIONS` based on requirements
- Increase `SCORE_THRESHOLD` for stricter reviews

## Dependencies

- **fastapi** - Web framework
- **pydantic** - Data validation
- **langchain** - LLM abstractions
- **langgraph** - Workflow orchestration
- **openai** - OpenAI API client
- **python-dotenv** - Environment configuration

## Contributing

Follow the structure and use type hints for all new code.
