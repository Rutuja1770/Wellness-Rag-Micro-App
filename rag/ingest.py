from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from chunking import chunk_docs

loader = TextLoader("data/yoga_docs/yoga.txt")
docs = loader.load()

chunks = chunk_docs(docs)

embedding = SentenceTransformerEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

db = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="chroma_db"
)

db.persist()
print("✅ Knowledge ingested successfully")
