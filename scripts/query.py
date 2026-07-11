from llama_index.core import VectorStoreIndex

from app.embeddings import embed_model
from app.vector_store import vector_store

index = VectorStoreIndex.from_vector_store(
    vector_store=vector_store,
    embed_model=embed_model,
)

retriever = index.as_retriever(
    similarity_top_k=3,
)

while True:

    question = input("\nAsk your question (exit to quit): ")

    if question.lower() == "exit":
        break

    results = retriever.retrieve(question)

    print("\n" + "=" * 80)
    print("Top Matches")
    print("=" * 80)

    if not results:
        print("No results found.")
        continue

    for i, result in enumerate(results, start=1):

        metadata = result.node.metadata

        print(f"\nResult {i}")
        print("-" * 80)
        print(f"Score : {result.score:.4f}")
        print(f"Page  : {metadata.get('page')}")
        print(f"Source: {metadata.get('source')}")
        print()

        print(result.node.text[:1000])