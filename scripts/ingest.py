from pathlib import Path
from pypdf import PdfReader

from llama_index.core import (
    Document,
    VectorStoreIndex,
    StorageContext,
)
from llama_index.core.node_parser import SentenceSplitter

from app.cleaner import clean_text
from app.embeddings import embed_model
from app.vector_store import vector_store

# -------------------------------
# Load PDF manually
# -------------------------------

pdf_path = Path("data") / "English Protocol Book.pdf"

reader = PdfReader(str(pdf_path))

documents = []

print("\nReading PDF...")

for page_no, page in enumerate(reader.pages, start=1):

    text = page.extract_text()

    if not text:
        continue

    text = clean_text(text)

    doc = Document(
        text=text,
        metadata={
            "page": page_no,
            "source": pdf_path.name,
        },
    )

    documents.append(doc)

print(f"Loaded {len(documents)} pages.")

# -------------------------------
# Chunk Documents
# -------------------------------

splitter = SentenceSplitter(
    chunk_size=512,
    chunk_overlap=50,
)

nodes = splitter.get_nodes_from_documents(documents)

print(f"Created {len(nodes)} chunks.")

# -------------------------------
# Store in Qdrant
# -------------------------------

storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

print("\nGenerating embeddings...")

index = VectorStoreIndex(
    nodes,
    storage_context=storage_context,
    embed_model=embed_model,
)

print("\nIndex created successfully!")

print(f"Collection : health_remedier")

print(f"Total Nodes : {len(nodes)}")

print("\nFinished!")