# Vestaff RAG Assistant

A production-grade Retrieval-Augmented Generation (RAG) application built using **FastAPI**, **LangChain**, **FAISS**, **Groq Llama 3.3**, **SQLite**, and **Streamlit**.

The application answers questions strictly from the uploaded AWS Customer Agreement by retrieving the most relevant document chunks using semantic search and generating grounded responses using a Large Language Model (LLM).

---

## Features

- Semantic document retrieval using FAISS vector database
- SentenceTransformer embeddings (`all-MiniLM-L6-v2`)
- Llama 3.3 70B via Groq API
- FastAPI REST backend
- Streamlit frontend
- SQLite query logging
- Analytics dashboard
- Prompt engineering for grounded responses
- Source page attribution
- Retrieved context (citation UI)
- Chat history
- Health check endpoint

---

# Architecture

```text
                +-----------------------+
                |     PDF Document      |
                +-----------+-----------+
                            |
                            |
                     PyPDFLoader
                            |
                            |
          RecursiveCharacterTextSplitter
                            |
                            |
              SentenceTransformer Embeddings
                            |
                            |
                    FAISS Vector Store
                            |
                            |
                     Similarity Search
                            |
                            |
                    Retrieved Chunks
                            |
                            |
                  Prompt Engineering
                            |
                            |
                Groq Llama 3.3 70B Model
                            |
                            |
                     Generated Answer
                            |
                            |
                    FastAPI REST API
                            |
                            |
                  Streamlit User Interface
```

---

# Tech Stack

| Category | Technology |
|----------|------------|
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Groq Llama 3.3 70B |
| Framework | LangChain |
| Embeddings | SentenceTransformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Database | SQLite |
| Language | Python |
| API Validation | Pydantic |

---

# Project Structure

```text
vestaff-rag/
│
├── backend/
│   ├── analytics.py
│   ├── config.py
│   ├── database.py
│   ├── ingest.py
│   ├── main.py
│   ├── models.py
│   ├── rag.py
│   ├── schemas.py
│   └── utils.py
│
├── frontend/
│   └── Home.py
│
├── data/
│   └── AWS_Customer_Agreement.pdf
│
├── vectorstore/
│
├── database/
│
├── requirements.txt
├── README.md
└── .env
```

---

# RAG Pipeline

1. Load the PDF document.
2. Split the document into overlapping chunks.
3. Generate dense vector embeddings.
4. Store embeddings inside FAISS.
5. Receive a user question.
6. Retrieve the top-k semantically similar chunks.
7. Construct a grounded prompt.
8. Generate an answer using Groq Llama 3.3.
9. Return:
   - Answer
   - Source page
   - Retrieved context
   - Response time
10. Log the interaction into SQLite.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/sidhanth01/vestaff-rag-assistant.git
cd vestaff-rag-assistant
```

---

## Create Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key
```

---

# Ingest the Document

```bash
python backend/ingest.py
```

This command:

- Loads the PDF
- Splits the document into chunks
- Generates embeddings
- Creates the FAISS vector database

---

# Run Backend

```bash
uvicorn backend.main:app --reload --port 8001
```

Backend will start at

```
http://localhost:8001
```

---

# Run Frontend

```bash
streamlit run frontend/Home.py
```

Frontend will start at

```
http://localhost:8501
```

---

# API Endpoints

## Health Check

```http
GET /health
```

Response

```json
{
  "status": "healthy"
}
```

---

## Ask Question

```http
POST /ask
```

Request

```json
{
  "question": "What happens if payment is delayed?"
}
```

Example Response

```json
{
  "answer": "...",
  "source_page": 3,
  "source_section": "AWS_Customer_Agreement.pdf",
  "retrieved_chunk": "...",
  "response_time_seconds": 0.41
}
```

---

## Analytics

```http
GET /analytics
```

Returns

- Total Questions
- Average Response Time
- Success Rate
- Answered Questions
- Failed Questions

---
---

# Database Logging

Every user query is stored in SQLite.

Logged information:

- Question
- Generated Answer
- Source Page
- Source Document
- Response Time
- Answer Status
- Timestamp

This enables:

- Performance analysis
- Query auditing
- Latency tracking
- Success rate calculation
- Future evaluation and debugging

---

# Future Improvements

Potential enhancements include:

- Hybrid Search (BM25 + Dense Retrieval)
- Streaming LLM responses
- Multi-document support
- User authentication
- PDF upload through the UI
- Query caching
- Cross-encoder reranking
- Conversation-aware retrieval
- Evaluation pipeline using RAGAS
- Docker deployment
- CI/CD pipeline
- Kubernetes deployment
- Cloud object storage integration
- Monitoring with Prometheus and Grafana

---

# Limitations

Current limitations include:

- Supports a single PDF document.
- Session-based chat history.
- CPU-based embedding generation.
- No authentication.
- No document upload from the frontend.
- Retrieval uses similarity search without reranking.

---

# Testing Questions

Example questions used for testing:

- What happens if payment is delayed?
- How can AWS terminate the agreement?
- What are the customer's responsibilities?
- What warranties are provided?
- What are AWS's limitations of liability?
- How are disputes resolved?
- When does the agreement become effective?
- Can AWS modify the agreement?
- What happens after termination?
- What payment methods are accepted?

---

# Author

**Sidhanth L**

AI / ML Engineer

LinkedIn: www.linkedin.com/in/sidhanthl
