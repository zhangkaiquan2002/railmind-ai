
def split_text(text, chunk_size=1000, overlap=200):
    """
    Split long text into smaller chunks.

    chunk_size: maximum number of characters per chunk.
    overlap: number of overlapping characters.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []

    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks


def create_document_chunks(pages, source_name):
    """
    Create chunks while preserving source and page metadata.
    """

    all_chunks = []

    for page in pages:
        page_chunks = split_text(page["text"])

        for index, chunk in enumerate(page_chunks):
            all_chunks.append({
                "chunk_id": f"page_{page['page']}_chunk_{index}",
                "source": source_name,
                "page": page["page"],
                "text": chunk
            })

    return all_chunks
