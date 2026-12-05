
from pdf_parser import extract_pdf


def split_into_chunks(file_name, chunk_size=400, overlap=50):
    if overlap >= chunk_size:
        raise ValueError("Перекрытие должно быть меньше размера чанка.")

    pages = extract_pdf(file_name)
    chunks = []

    for page in pages:
        page_number = page["page"]
        words = page["text"].split()

        left_border = 0
        chunk_id = 1

        while left_border < len(words):
            right_border = min(
                left_border + chunk_size,
                len(words)
            )

            chunk_text = " ".join(
                words[left_border:right_border]
            )

            chunks.append({
                "page": page_number,
                "chunk_id": chunk_id,
                "text": chunk_text
            })

            chunk_id += 1
            left_border += chunk_size - overlap

    return chunks
