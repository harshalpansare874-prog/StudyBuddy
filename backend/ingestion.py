import pymupdf
def extract_text(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    pages = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text().strip()
        if text:
            pages.append({"page": page_number, "text": text})
    doc.close()
    return pages

def chunk_text(pages, chunk_size=500, overlap=100):
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk_size or overlap")

    chunks = []

    for page in pages:
        text = page["text"]
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunked_text = text[start:end]
            chunks.append({"page": page["page"], "text": chunked_text})
            if end == len(text):
                break
            start += chunk_size - overlap
    return chunks

