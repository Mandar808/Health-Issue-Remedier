from llama_index.core import SimpleDirectoryReader

# Folder containing PDFs
DATA_PATH = "data"

# Load all supported documents from the folder
documents = SimpleDirectoryReader(DATA_PATH).load_data()

print("=" * 60)
print(f"Total Documents Loaded : {len(documents)}")
print("=" * 60)

# Display basic information
for i, doc in enumerate(documents):
    print(f"\nDocument {i+1}")
    print("-" * 60)
    print("Characters :", len(doc.text))
    print("\nPreview:\n")
    print(doc.text[:1000])  # first 1000 characters