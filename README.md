# Cortex AI

**An AI-powered Knowledge Base and Document Assistant.**

Cortex AI is a backend-focused project designed to explore modern backend engineering and AI integration using FastAPI, MongoDB, Pydantic and Large Language Models (LLMs).

The application aims to let users upload documents, process their contents, perform semantic searches and interact with their personal knowledge base through an AI-powered conversational interface.

## Project Objectives

This project is being developed as a 30-day engineering challenge to gain practical experience in:

- Building asynchronous REST APIs with FastAPI.
- Data validation and serialization using Pydantic V2.
- Designing and managing document databases using MongoDB.
- Implementing authentication and authorization.
- Working with LLM APIs and embeddings.
- Understanding Retrieval-Augmented Generation (RAG).
- Implementing semantic and vector search.
- Writing maintainable, modular backend applications.
- Testing, containerization and deployment.

## Technology Stack

### Backend
- Python
- FastAPI
- Pydantic V2
- Uvicorn

### Database
- MongoDB
- PyMongo Async
- MongoDB Atlas Vector Search

### Artificial Intelligence
- Large Language Models (LLMs)
- Text Embeddings
- Semantic Search
- Retrieval-Augmented Generation (RAG)

### Development Tools
- Git and GitHub
- Docker
- Pytest
- Postman

## Planned Features

### 1. Authentication
- User registration and login.
- JWT-based authentication.
- Secure password hashing.
- User-specific resource access.

### 2. Document Management
- Upload PDF, TXT and Markdown documents.
- Extract text from uploaded files.
- Store document metadata in MongoDB.
- Manage and delete uploaded documents.
- Track document processing status.

### 3. AI Document Processing
- Split documents into smaller text chunks.
- Generate vector embeddings.
- Store embeddings in MongoDB.
- Perform semantic searches.
- Generate document summaries.

### 4. AI Conversational Assistant
- Ask questions about uploaded documents.
- Retrieve relevant document chunks.
- Generate context-aware responses.
- Display references to source documents.
- Maintain conversation history.

### 5. Advanced Features
- Streaming AI responses.
- Background document processing.
- API rate limiting.
- Usage tracking.
- Automated testing.
- Docker-based deployment.

## Project Architecture

The application will follow a modular architecture with separate responsibilities for:

- **Routers:** HTTP endpoints and request handling.
- **Schemas:** Pydantic request and response validation.
- **Models:** Database document structures.
- **Services:** Business logic and AI orchestration.
- **Repositories:** Database operations.
- **Core:** Application configuration, security and database connections.
- **Utils:** Document parsing and text-processing utilities.

## Project Structure

```text
cortex-ai/
│
├── app/
│   ├── core/
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   ├── repositories/
│   ├── utils/
│   └── main.py
│
├── tests/
├── uploads/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- MongoDB instance (planned integration)
- Git

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cortex-ai.git

cd cortex-ai
```

### Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\\Scripts\\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
uvicorn app.main:app --reload
```

API documentation will be available at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

*Note: Setup instructions and dependencies will evolve as development progresses.*

## Development Roadmap

| Timeline | Milestone | Status |
|---|---|---|
| Days 1–7 | FastAPI fundamentals and authentication | In Progress |
| Days 8–14 | MongoDB integration and document management | Planned |
| Days 15–21 | Embeddings, vector search and RAG | Planned |
| Days 22–30 | Testing, optimization and deployment | Planned |

## Engineering Principles

- Keep business logic separate from API routes.
- Use asynchronous operations where appropriate.
- Validate external input using Pydantic.
- Follow secure authentication practices.
- Keep configuration and secrets outside source code.
- Write testable and maintainable code.
- Document architectural decisions.

## Project Status

Currently under active development as a 30-day learning and engineering project.

## License

This project is intended for educational and portfolio purposes. A formal license will be added separately.
