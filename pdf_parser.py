import pymupdf

def extract_pdf(path):
    document = pymupdf.open(path)
    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text
            })

    document.close()
    return pages