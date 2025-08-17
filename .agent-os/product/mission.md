# Product Mission

> Last Updated: 2025-08-17
> Version: 1.0.0

## Pitch

TestSolver AI is a simple API that processes test documents and returns questions with answers. Upload PDF or image files, and get back extracted questions with AI-generated answers using advanced RAG multi-agent processing.

## Users

**Developers**
- Building educational applications
- Need test processing capabilities
- Want to extract questions and answers from documents

**Educational Service Providers**
- Companies building test prep tools
- Platforms creating study materials
- Apps needing document analysis

## The Problem

**Manual Question Extraction**
Extracting questions from test documents requires manual typing and formatting, taking significant time and effort.

**Answer Generation Complexity**
Creating comprehensive answers requires research and domain expertise that's time-consuming to produce manually.

**Document Format Challenges**
Handling various file formats (PDF, images) and extracting structured data requires specialized processing capabilities.

## Differentiators

**Multi-Agent RAG Processing**
Uses CrewAI with LangChain for sophisticated question extraction and answer generation through coordinated AI agents.

**Simple API Interface**
Straightforward REST endpoints - upload files, get questions and answers back.

**Multiple File Format Support**
Handles both PDF documents and image files with robust OCR processing.

## Key Features

### File Processing
- **PDF Support**: Extract text and questions from PDF documents
- **Image Support**: OCR processing for scanned tests and images
- **Multi-format**: Handle various document types seamlessly

### AI Processing
- **Question Extraction**: Identify and extract test questions from documents
- **Answer Generation**: Generate comprehensive answers using Gemini LLM
- **RAG Pipeline**: Multi-agent system with CrewAI and LangChain integration

### API Features
- **Simple Endpoints**: Upload file, get questions and answers
- **JSON Response**: Structured output with questions and corresponding answers
- **Async Processing**: Handle large files without blocking