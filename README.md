# TestSolver AI

A simple API that processes test documents (PDF/images) and returns questions with AI-generated answers using RAG multi-agent processing.

## Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- Redis

### Setup

1. **Clone and navigate to the project**
   ```bash
   cd Learn-Claude-Code
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database and Redis URLs
   ```

5. **Setup database**
   ```bash
   # Ensure PostgreSQL is running and create database
   createdb testsolverdb
   
   # Run migrations
   alembic upgrade head
   ```

6. **Start Redis**
   ```bash
   redis-server
   ```

7. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at http://localhost:8000 with automatic documentation at http://localhost:8000/docs

## Development

See [CLAUDE.md](claude.md) for detailed development instructions and project guidelines.

## Phase 0 Status

✅ Project initialization complete
✅ Development environment ready
⏳ Infrastructure setup in progress

## Architecture

- **FastAPI** - Async web framework
- **PostgreSQL** - Primary database
- **Redis** - Caching and task queue
- **CrewAI + LangChain** - RAG multi-agent processing (Phase 1)
- **Gemini** - LLM integration (Phase 1)