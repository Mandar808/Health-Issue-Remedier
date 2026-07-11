from llama_index.llms.ollama import Ollama

llm = Ollama(
    model="phi3:mini",
    request_timeout=300.0,
    temperature=0.0,
)