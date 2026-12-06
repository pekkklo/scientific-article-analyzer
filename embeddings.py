
import ollama

MODEL_NAME = "hf.co/ggml-org/bge-m3-Q8_0-GGUF:Q8_0"


def embed_text(text, prefix=""):
    response = ollama.embed(
        model=MODEL_NAME,
        input=f"{prefix}{text}"
    )

    return response["embeddings"][0]


def embed_chunks(chunks):
    for chunk in chunks:
        chunk["embedding"] = embed_text(
            chunk["text"],
            prefix="passage: "
        )

    return chunks
