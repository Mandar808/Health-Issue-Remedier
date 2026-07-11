from qdrant_client import QdrantClient
from llama_index.vector_stores.qdrant import QdrantVectorStore

client = QdrantClient(path="./db")

vector_store = QdrantVectorStore(
    client=client,
    collection_name="health_remedier",
)