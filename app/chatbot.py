from llama_index.core import VectorStoreIndex

from app.vector_store import vector_store
from app.embeddings import embed_model
from app.llm import llm
from app.prompt import SYSTEM_PROMPT
from app.memory import memory

# -------------------------
# Load Vector Index
# -------------------------

index = VectorStoreIndex.from_vector_store(
    vector_store=vector_store,
    embed_model=embed_model,
)

retriever = index.as_retriever(
    similarity_top_k=4
)


def ask(question: str):

    # -------------------------
    # Retrieve relevant chunks
    # -------------------------

    results = retriever.retrieve(question)

    if not results:
        return "I could not find this information in the uploaded millet document."

    # -------------------------
    # Build concise context
    # -------------------------

    context = ""

    for result in results:
        text = result.node.text.replace("\n", " ")
        context += text[:500] + "\n\n"

    # -------------------------
    # Last two conversation turns
    # -------------------------

    history = list(memory.messages)[-4:]

    history_text = ""

    for msg in history:
        history_text += f"{msg['role']}: {msg['content']}\n"

    # -------------------------
    # Prompt
    # -------------------------

    prompt = f"""
{SYSTEM_PROMPT}

Conversation History:

{history_text}

Document Context:

{context}

User Question:

{question}

Instructions:

- Answer ONLY from the document context.
- Never make up information.
- If the answer is not present, say:
"I could not find this information in the uploaded millet document."
- Keep the answer under 120 words.
"""

    # -------------------------
    # Generate response
    # -------------------------

    response = llm.complete(prompt)

    answer = response.text.strip()

    # -------------------------
    # Save conversation
    # -------------------------

    memory.add("User", question)
    memory.add("Assistant", answer)

    # -------------------------
    # Sources
    # -------------------------

    source_lines = []

    for r in results:

        page = r.node.metadata.get("page", "?")

        source = r.node.metadata.get(
            "source",
            "Unknown PDF"
        )

        source_lines.append(f"• {source} (Page {page})")

    source_lines = sorted(set(source_lines))

    return answer + "\n\n📄 Sources\n" + "\n".join(source_lines)