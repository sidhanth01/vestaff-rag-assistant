import time
from typing import Dict, List

from langchain.prompts import PromptTemplate
from langchain.schema import Document
from langchain_groq import ChatGroq

from pathlib import Path

from backend.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    MAX_CONTEXT_CHUNKS,
    MAX_TOKENS,
    TEMPERATURE,
    TOP_K,
)
from backend.ingest import load_vectorstore


PROMPT_TEMPLATE = """
You are an AI assistant that answers questions ONLY using the provided document context.

Instructions:
- Answer ONLY from the provided context.
- Do NOT use any outside knowledge or make assumptions.
- If the answer is not present in the context, reply EXACTLY:
  "I couldn't find the answer in the provided document."
- Keep the answer concise, professional, and easy to understand.
- If the context contains conditions, exceptions, limitations, dates, or percentages, include them in your answer.
- Do not mention that you were given context.
- Do not reference page numbers in the answer.
- If multiple retrieved passages contain relevant information, combine them into one coherent answer.
- Do not invent or infer missing information.

Context:
{context}

Question:
{question}

Answer:
"""


class RAGPipeline:
    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Please check your .env file."
            )

        self.vectorstore = load_vectorstore()

        self.retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": TOP_K},
        )

        self.llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model=GROQ_MODEL,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )

        self.prompt = PromptTemplate(
            template=PROMPT_TEMPLATE,
            input_variables=[
                "context",
                "question",
            ],
        )

    def _retrieve_documents(
        self,
        question: str,
    ) -> List[Document]:

        return self.retriever.invoke(question)

    def _build_context(
        self,
        documents: List[Document],
    ) -> str:

        context = []

        for document in documents[:MAX_CONTEXT_CHUNKS]:
            context.append(document.page_content)

        return "\n\n".join(context)

    def _extract_source(
        self,
        documents: List[Document],
    ) -> Dict:

        if not documents:
            return {
                "page": None,
                "section": None,
            }

        metadata = documents[0].metadata

        page = metadata.get("page")

        source = Path(
    metadata.get(
        "source",
        "AWS_Customer_Agreement.pdf",
    )
).name

        return {
            "page": page + 1 if page is not None else None,
            "section": source,
        }

    def _extract_retrieved_chunk(
        self,
        documents: List[Document],
    ) -> Dict:

        if not documents:
            return {
                "chunk": None,
                "chunk_id": None,
            }

        return {
            "chunk": documents[0].page_content,
            "chunk_id": documents[0].metadata.get("chunk_id"),
        }

    def _generate_explanation(
        self,
        documents: List[Document],
    ) -> str:

        if not documents:
            return (
                "No relevant information was retrieved from the document."
            )

        metadata = documents[0].metadata

        page = metadata.get("page")

        if page is not None:
            page += 1

        return (
            f"This answer is based on content retrieved from page {page}. "
            "The retrieved passage was identified as the most relevant "
            "to your question and provided as context for the language model."
        )

    def ask(
        self,
        question: str,
    ) -> Dict:

        start_time = time.perf_counter()

        documents = self._retrieve_documents(question)

        if not documents:
            return {
                "answer": (
                    "I couldn't find the answer in the provided document."
                ),
                "source_page": None,
                "source_section": None,
                "retrieved_chunk": None,
                "chunk_id": None,
                "explanation": (
                    "No relevant information was retrieved from the document."
                ),
                "response_time_seconds": round(
                    time.perf_counter() - start_time,
                    2,
                ),
                "is_answer_found": False,
            }

        context = self._build_context(documents)

        prompt = self.prompt.format(
            context=context,
            question=question,
        )

        response = self.llm.invoke(prompt)

        answer = response.content.strip()

        source = self._extract_source(documents)

        retrieved = self._extract_retrieved_chunk(documents)

        response_time = round(
            time.perf_counter() - start_time,
            2,
        )

        answer_found = (
            "couldn't find the answer"
            not in answer.lower()
        )

        return {
            "answer": answer,
            "source_page": source["page"],
            "source_section": source["section"],
            "retrieved_chunk": retrieved["chunk"],
            "chunk_id": retrieved["chunk_id"],
            "explanation": self._generate_explanation(documents),
            "response_time_seconds": response_time,
            "is_answer_found": answer_found,
        }


rag_pipeline = RAGPipeline()