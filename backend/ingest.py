import logging
import shutil
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.config import (
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    EMBEDDING_MODEL,
    FAISS_INDEX_PATH,
    PDF_PATH,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


class DocumentIngestor:
    def __init__(self) -> None:
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def load_documents(self):
        """Load the PDF document."""

        pdf_path = Path(PDF_PATH)

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"PDF not found: {pdf_path}"
            )

        logger.info("Loading PDF...")

        loader = PyPDFLoader(str(pdf_path))

        documents = loader.load()

        logger.info("Loaded %d pages.", len(documents))

        return documents

    def split_documents(self, documents):
        """Split the document into chunks."""

        logger.info("Splitting document into chunks...")

        chunks = self.text_splitter.split_documents(documents)

        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = index + 1
            chunk.metadata["source"] = Path(PDF_PATH).name

        logger.info("Created %d chunks.", len(chunks))

        return chunks

    def create_vectorstore(self, chunks):
        """Create and save the FAISS index."""

        index_path = Path(FAISS_INDEX_PATH)

        if index_path.exists():
            logger.info("Removing existing vector index...")
            shutil.rmtree(index_path)

        logger.info("Generating embeddings...")

        vectorstore = FAISS.from_documents(
            documents=chunks,
            embedding=self.embeddings,
        )

        logger.info("Saving FAISS index...")

        vectorstore.save_local(str(index_path))

        logger.info("Vector database saved successfully.")

        return vectorstore

    def ingest(self):
        documents = self.load_documents()

        chunks = self.split_documents(documents)

        vectorstore = self.create_vectorstore(chunks)

        return vectorstore, len(chunks)


def load_vectorstore():
    """Load an existing FAISS vector database."""

    index_path = Path(FAISS_INDEX_PATH)

    if not index_path.exists():
        raise FileNotFoundError(
            "Vector database not found. Please run ingest.py first."
        )

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    logger.info("Loading FAISS index...")

    return FAISS.load_local(
        str(index_path),
        embeddings,
        allow_dangerous_deserialization=True,
    )


def ingest_documents():
    ingestor = DocumentIngestor()

    _, total_chunks = ingestor.ingest()

    return total_chunks


if __name__ == "__main__":
    try:
        total_chunks = ingest_documents()

        print("\n" + "=" * 50)
        print("Document indexed successfully.")
        print(f"Total chunks : {total_chunks}")
        print(f"Saved index  : {FAISS_INDEX_PATH}")
        print("=" * 50)

    except Exception as error:
        logger.exception("Document ingestion failed.")
        raise error