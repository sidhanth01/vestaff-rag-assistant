from typing import Optional

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        description="User question to be answered from the document.",
    )


class QueryResponse(BaseModel):
    answer: str

    source_page: Optional[int] = None

    source_section: Optional[str] = None

    retrieved_chunk: Optional[str] = None

    chunk_id: Optional[int] = None

    explanation: str

    response_time_seconds: float

    is_answer_found: bool