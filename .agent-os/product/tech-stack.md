# Technical Stack

> Last Updated: 2025-08-17
> Version: 1.0.0

## Application Framework

- **Framework:** FastAPI
- **Version:** Latest stable
- **Server:** Uvicorn ASGI server
- **Language:** Python 3.11+

## Database

- **Primary Database:** PostgreSQL
- **ORM:** SQLAlchemy with async support
- **Migrations:** Alembic
- **Driver:** asyncpg for async PostgreSQL connections

## Vector Database

- **Framework:** ChromaDB
- **Purpose:** RAG document processing and semantic search
- **Integration:** LangChain vector store
- **Search:** Context retrieval for multi-agent processing

## Background Processing

- **Task Queue:** Celery
- **Message Broker:** Redis
- **Purpose:** Async file processing and AI agent coordination

## AI & Machine Learning

- **Primary LLM:** Gemini
- **Multi-Agent Framework:** CrewAI
- **RAG Framework:** LangChain
- **Use Cases:** Question extraction, answer generation
- **Embeddings:** Vector search for document processing

## Document Processing

- **PDF Processing:** PyMuPDF (fitz)
- **OCR Engine:** Pytesseract
- **Image Processing:** Pillow (PIL)
- **Text Extraction:** For question identification and processing

## API Framework

- **Framework:** Pydantic for request/response validation
- **File Uploads:** python-multipart for PDF/image handling
- **Response Format:** JSON with questions and answers structure