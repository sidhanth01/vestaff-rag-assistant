from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    Integer,
    String,
    Text,
)

from backend.database import Base


class QueryLog(Base):
    __tablename__ = "query_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    question = Column(
        Text,
        nullable=False,
    )

    answer = Column(
        Text,
        nullable=False,
    )

    source_page = Column(
        Integer,
        nullable=True,
    )

    source_section = Column(
        String(255),
        nullable=True,
    )

    chunk_id = Column(
        Integer,
        nullable=True,
    )

    retrieved_chunk = Column(
        Text,
        nullable=True,
    )

    response_time = Column(
        Float,
        nullable=False,
    )

    is_answer_found = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )