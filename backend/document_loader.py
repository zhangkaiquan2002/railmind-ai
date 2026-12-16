
from pathlib import Path
from pypdf import PdfReader
from backend.text_splitter import create_document_chunks

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# PDF document location
PDF_PATH = (
    PROJECT_ROOT
    / "documents"
    / "railway_circulation_regulation.pdf"
)


def load_pdf(file_path):
    """
    Read a PDF file and extract text page by page.
    """

    reader = PdfReader(str(file_path))

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "page": page_number,
                "text": text
            })

    return documents


if __name__ == "__main__":
    pages = load_pdf(PDF_PATH)

    print("PDF loading completed!")
    print(f"Total extracted pages: {len(pages)}")

    chunks = create_document_chunks(
        pages,
        source_name=PDF_PATH.name
    )

    print(f"Total text chunks: {len(chunks)}")

    if chunks:
        print("\nFirst chunk preview:")
        print(chunks[0]["text"][:500])

        print("\nFirst chunk metadata:")
        print({
            "chunk_id": chunks[0]["chunk_id"],
            "source": chunks[0]["source"],
            "page": chunks[0]["page"]
        })

