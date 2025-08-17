# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

TestSolver is a FastAPI-based application that processes educational test documents, generates AI-powered answers, and provides automated grading capabilities. The system uses OCR for document processing, vector databases for semantic search, and the  for intelligent answer generation and grading.

## Core Architecture

- **FastAPI** - Async web framework for API endpoints
- **PostgreSQL** - Relational database for tests, questions, answers, and grades
- **Vector Database** - ChromaDB/Pinecone for document embeddings and semantic search
- **Celery + Redis** - Background task processing for long-running operations
- **Gemini** - llm model
- **CrewAI** - 
- **OCR Processing** - Multi-language document text extraction (RTL/LTR support)

## Development Commands

### Environment Setup
- `python -m venv venv` - Create virtual environment
- `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows) - Activate environment
- `pip install -r requirements.txt` - Install dependencies
- `pip install -r requirements-dev.txt` - Install development dependencies

### Application Commands
- `uvicorn main:app --reload` - Start development server with auto-reload
- `uvicorn main:app --host 0.0.0.0 --port 8000` - Start production server
- `python -m uvicorn main:app --reload --log-level debug` - Start with debug logging

### Database Commands
- `alembic upgrade head` - Apply database migrations
- `alembic revision --autogenerate -m "description"` - Create new migration
- `alembic downgrade -1` - Rollback last migration
- `psql -U username -d testsolverdb` - Connect to PostgreSQL database

### Background Processing
- `celery -A app.worker worker --loglevel=info` - Start Celery worker
- `celery -A app.worker beat --loglevel=info` - Start Celery beat scheduler
- `redis-server` - Start Redis server
- `redis-cli` - Connect to Redis CLI

### Testing Commands
- `pytest` - Run all tests
- `pytest -v --tb=short` - Run tests with verbose output
- `pytest tests/test_api/` - Run specific test directory
- `pytest -k "test_ingest"` - Run tests matching pattern
- `pytest --cov=app --cov-report=html` - Run tests with coverage report

### Code Quality
- `black .` - Format code
- `isort .` - Sort imports
- `flake8` - Run linting
- `mypy app/` - Run type checking

## API Endpoints



## Key Dependencies

### Core Framework
- `fastapi` - Modern async web framework
- `uvicorn` - ASGI server
- `pydantic` - Data validation and serialization

### Database & ORM
- `sqlalchemy` - Database ORM
- `alembic` - Database migrations
- `asyncpg` - Async PostgreSQL driver

### Background Processing
- `celery` - Distributed task queue
- `redis` - Message broker and caching

### AI & Vector Processing
- `gemini` - 
- `chromadb` - Vector database for embeddings
- `sentence-transformers` - Text embeddings

### Document Processing
- `PyMuPDF` - PDF processing
- `pytesseract` - OCR text extraction
- `Pillow` - Image processing

### HTTP & Utilities
- `httpx` - Async HTTP client
- `python-multipart` - File upload support

## Database Models

### Core Entities
- **Test** - Represents a test document with metadata
- **Question** - Individual questions extracted from tests
- **Answer** - AI-generated or user-provided answers
- **Grade** - Grading results and scores
- **User** - User information for personalized grading

### Relationships
- Test → Questions (1:many)
- Question → Answers (1:many)
- Grade → Question feedback (1:many)

## Background Task Patterns

### Async Processing
- Document ingestion (OCR, chunking, embedding)
- AI answer generation for multiple questions
- Grading comparison between user answers and answer keys
- Cache warming for explanations and feedback

### Task Status Tracking
- Return operation_id for long-running tasks
- Implement status polling endpoints
- Store task results in database for retrieval

## Vector Database Operations

### Document Ingestion
- Chunk documents into semantic segments
- Generate embeddings using sentence transformers
- Store in ChromaDB with metadata (test_id, question_number, page)

### Semantic Search
- Query vector DB for relevant context
- Retrieve top-k similar chunks for question answering
- Combine vector search with keyword filtering

## Error Handling Standards

### HTTP Status Codes
- `400` - Invalid request parameters
- `404` - Resource not found
- `422` - Validation errors
- `500` - Internal server errors
- `503` - Service unavailable (background tasks)

### Error Response Format
```json
{
  "error": "error_type",
  "message": "Human readable message",
  "details": {"field": "validation details"},
  "request_id": "uuid"
}
```

## Testing Strategy

### Test Categories
- **Unit Tests** - Individual function and class testing
- **Integration Tests** - Database and external API integration
- **API Tests** - FastAPI endpoint testing with TestClient
- **Background Task Tests** - Celery task testing

### Test Data Management
- Use factories for test data generation
- Mock external APIs (Anthropic, vector DB)
- Separate test database configuration
- Clean up test data between runs

### Async Testing Patterns
```python
@pytest.mark.asyncio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/api/tests/ingest", json=test_data)
        assert response.status_code == 200
```

## Configuration Management

### Environment Variables
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection for Celery
- `ANTHROPIC_API_KEY` - Claude API authentication
- `VECTOR_DB_URL` - ChromaDB/Pinecone configuration
- `LOG_LEVEL` - Application logging level

### Settings Structure
- Use Pydantic BaseSettings for configuration
- Separate development, testing, and production configs
- Environment-specific database connections

## Deployment Considerations

### Production Requirements
- PostgreSQL with proper indexing
- Redis cluster for high availability
- Multiple Celery workers for background processing
- Vector database with persistence
- Load balancer for API endpoints

### Monitoring
- API response time metrics
- Background task success/failure rates
- Database connection pooling
- Vector database query performance

## Development Workflow

### Before Starting
1. Ensure PostgreSQL and Redis are running
2. Apply latest database migrations
3. Start Celery worker for background tasks
4. Verify API key configurations

### During Development
1. Use async/await patterns consistently
2. Add type hints for all functions
3. Write tests for new endpoints
4. Update API documentation
5. Monitor background task performance

### Before Committing
1. Run full test suite: `pytest`
2. Check code formatting: `black --check .`
3. Sort imports: `isort --check-only .`
4. Run linting: `flake8`
5. Run type checking: `mypy app/`
6. Test API endpoints manually or with automated tests