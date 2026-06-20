from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

VECTORSTORE_DIR = BASE_DIR / "vectorstore"
FAISS_INDEX_PATH = str(VECTORSTORE_DIR / "faiss_index")

DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "logs.db"

# Input document
PDF_FILE_NAME = "AWS_Customer_Agreement.pdf"
PDF_PATH = DATA_DIR / PDF_FILE_NAME

# Text chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Retrieval
TOP_K = 4
MAX_CONTEXT_CHUNKS = 4

# Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

TEMPERATURE = 0.2
MAX_TOKENS = 512

# SQLite
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# FastAPI
APP_NAME = "Vestaff RAG API"
APP_VERSION = "1.0.0"

# Create required folders
DATA_DIR.mkdir(parents=True, exist_ok=True)
VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)