from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from backend.analytics import AnalyticsService
from backend.config import APP_NAME, APP_VERSION
from backend.database import get_db, init_db
from backend.ingest import ingest_documents
from backend.models import QueryLog
from backend.rag import rag_pipeline
from backend.schemas import QueryRequest, QueryResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": "Vestaff RAG API is running."
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post(
    "/ask",
    response_model=QueryResponse,
)
def ask_question(
    request: QueryRequest,
    db: Session = Depends(get_db),
):
    try:
        result = rag_pipeline.ask(request.question)

        query_log = QueryLog(
            question=request.question,
            answer=result["answer"],
            source_page=result["source_page"],
            source_section=result["source_section"],
            chunk_id=result["chunk_id"],
            retrieved_chunk=result["retrieved_chunk"],
            response_time=result["response_time_seconds"],
            is_answer_found=result["is_answer_found"],
        )

        db.add(query_log)
        db.commit()

        return QueryResponse(**result)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )


@app.get("/analytics")
def analytics(
    db: Session = Depends(get_db),
):
    service = AnalyticsService(db)

    return service.get_analytics()


@app.post("/ingest")
def ingest():
    """
    Rebuild the FAISS vector database from the configured PDF.
    """

    try:
        total_chunks = ingest_documents()

        return {
            "status": "success",
            "message": "Document ingested successfully.",
            "total_chunks": total_chunks,
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )