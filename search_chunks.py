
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