# Vestaff RAG Assistant

A production-inspired Retrieval-Augmented Generation (RAG) application built using **FastAPI**, **LangChain**, **FAISS**, **Groq Llama 3.3**, **SQLite**, and **Streamlit**.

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
- Automatic document ingestion
- Modular project architecture
- Clean dark-themed UI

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
git clone <repository-url>
cd vestaff-rag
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

# Analytics Dashboard

The application maintains analytics for every query.

Tracked metrics include:

- Total Questions
- Successful Responses
- Failed Responses
- Average Latency
- Success Rate (%)
- Response Time

Analytics are calculated from the SQLite database and displayed in the Streamlit interface.

---

# Prompt Engineering

The application uses a carefully designed prompt to ensure that the LLM answers **only from the retrieved document context**.

Prompt objectives:

- Restrict the model to retrieved context
- Prevent hallucinations
- Return a standard fallback response when information is unavailable
- Produce concise and professional answers
- Preserve important conditions and exceptions from the document

---

# Retrieval Strategy

The application uses semantic retrieval with FAISS.

Pipeline:

1. Convert user question into an embedding.
2. Search the FAISS vector database.
3. Retrieve Top-K most relevant chunks.
4. Construct the prompt using retrieved chunks.
5. Generate the final answer.

Current configuration:

| Parameter | Value |
|-----------|-------|
| Chunk Size | 500 |
| Chunk Overlap | 100 |
| Top K | 4 |
| Max Context Chunks | 4 |

---

# Embedding Model

Sentence Transformer:

```
sentence-transformers/all-MiniLM-L6-v2
```

Reason for selection:

- Fast inference
- Lightweight
- Strong semantic similarity performance
- Excellent retrieval quality for RAG applications

---

# LLM

Groq API

Model:

```
llama-3.3-70b-versatile
```

Configuration:

| Parameter | Value |
|-----------|-------|
| Temperature | 0.2 |
| Max Tokens | 512 |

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

# Evaluation Metrics

Although this project focuses on retrieval and response generation, the following metrics are commonly used to evaluate production-grade RAG systems.

## Retrieval Metrics

### Context Precision

Measures how many retrieved chunks are actually relevant.

Higher is better.

---

### Context Recall

Measures whether the retrieval system successfully retrieved the information required to answer the question.

Higher is better.

---

### Retrieval Hit Rate

Percentage of queries where at least one relevant chunk is retrieved.

---

### Mean Reciprocal Rank (MRR)

Evaluates how highly the first relevant retrieved chunk is ranked.

Higher is better.

---

### Recall@K

Measures whether the correct chunk appears within the top K retrieved results.

---

## Generation Metrics

### Faithfulness

Measures whether the generated answer is fully supported by the retrieved context.

---

### Answer Relevancy

Measures how well the generated answer addresses the user's question.

---

### Context Utilization

Measures how effectively the retrieved context contributes to the generated answer.

---

### Hallucination Rate

Percentage of generated answers containing information not present in the retrieved context.

Lower is better.

---

## System Metrics

- Average Response Time
- Success Rate
- Failed Requests
- Total Queries
- Database Growth
- API Latency

---

# User Interface

The Streamlit interface provides:

- Dark theme
- Chat-style conversation layout
- Source attribution
- Retrieved context display
- Performance metrics
- Persistent chat history during the session

---

# Screenshots

## Home Screen

_Add screenshot here_

---

## Answer Generation

_Add screenshot here_

---

## Retrieved Context

_Add screenshot here_

---

## Analytics

_Add screenshot here_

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

# Demo

The demonstration includes:

1. Document ingestion
2. Backend startup
3. Frontend startup
4. Asking questions about the document
5. Viewing retrieved context
6. Viewing source attribution
7. Viewing analytics
8. Query logging in SQLite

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

# Security Considerations

- API keys are stored using environment variables.
- Sensitive configuration is excluded from version control.
- User inputs are validated using Pydantic.
- Answers are grounded using retrieved context to reduce hallucinations.

---

# License

This project was developed as part of the Vestaff AI Engineer Assessment.

The project is intended for educational and evaluation purposes.

---

# Author

**Sidhanth L**

AI / ML Engineer

GitHub: _Add your GitHub profile_

LinkedIn: _Add your LinkedIn profile_

---

## Acknowledgements

This project utilizes the following open-source technologies:

- FastAPI
- Streamlit
- LangChain
- FAISS
- Sentence Transformers
- Hugging Face
- Groq
- SQLite
- Pydantic

---

## Conclusion

This project demonstrates the implementation of a Retrieval-Augmented Generation (RAG) system capable of answering document-specific questions through semantic search and grounded response generation. The solution integrates modern AI components, including vector search, prompt engineering, LLM inference, analytics, and persistent logging, while maintaining a modular architecture suitable for future extensions and production-oriented enhancements.