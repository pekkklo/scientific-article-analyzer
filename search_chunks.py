import numpy as np
from embeddings import embed_text

STOP_WORDS = {
    "в", "на", "и", "или", "а", "но", "что", "как",
    "какие", "какая", "какой", "каких", "чем",
    "это", "для", "по", "из", "при", "с", "о",
    "рассматриваются", "рассматривается"
}

def search(chunks, keywords):
    results = []

    keywords = [
        word.lower().strip(".,?!:;()«»\"")
        for word in keywords
        if len(word.strip(".,?!:;()«»\"")) >= 4
        and word.lower().strip(".,?!:;()«»\"") not in STOP_WORDS
    ]

    for chunk in chunks:
        text = chunk["text"].lower()

        score = sum(
            1 for keyword in keywords
            if keyword in text
        )

        if score > 0:
            results.append((score, chunk))

    results.sort(key=lambda item: item[0], reverse=True)

    return [chunk for score, chunk in results]


def semantic_search(chunks, question, top_k=3, min_similarity=0.5):
    question_embedding = embed_text(
        question,
        prefix="query: "
    )

    vectors = np.array([
        chunk["embedding"] for chunk in chunks
    ])

    question_vector = np.array(question_embedding)

    similarities = np.dot(vectors, question_vector) / (
        np.linalg.norm(vectors, axis=1)
        * np.linalg.norm(question_vector)
    )

    ranked_indices = np.argsort(similarities)[::-1]

    results = []

    for index in ranked_indices[:top_k]:
        similarity = float(similarities[index])

        if similarity < min_similarity:
            continue

        chunk = chunks[index].copy()
        chunk["similarity"] = similarity
        results.append(chunk)

    return results
