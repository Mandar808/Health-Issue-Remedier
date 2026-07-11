from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter

# Load PDF
documents = SimpleDirectoryReader("data").load_data()

# Create chunker
splitter = SentenceSplitter(
    chunk_size=512,
    chunk_overlap=50
)

# Convert document into chunks (nodes)
nodes = splitter.get_nodes_from_documents(documents)

print("=" * 60)
print(f"Total Chunks Created : {len(nodes)}")
print("=" * 60)

# Display first 3 chunks
for i, node in enumerate(nodes[:3]):
    print(f"\nChunk {i+1}")
    print("-" * 60)
    print(node.text)