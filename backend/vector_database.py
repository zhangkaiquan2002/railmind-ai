
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

from backend.document_loader import load_pdf
from backend.text_splitter import create_document_chunks


# 1. Define project paths

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PDF_PATH = (
    PROJECT_ROOT
    / "documents"
    / "railway_circulation_regulation.pdf"
)

DATABASE_PATH = PROJECT_ROOT / "data" / "chroma_db"


# 2. Load embedding model

print("Loading embedding model...")

model = SentenceTransformer(
    "intfloat/multilingual-e5-small"
)


# 3. Load railway regulation PDF

print("\nLoading railway regulation...")

if not PDF_PATH.exists():
    raise FileNotFoundError(
        f"PDF file not found: {PDF_PATH}"
    )

pages = load_pdf(PDF_PATH)

chunks = create_document_chunks(
    pages,
    source_name=PDF_PATH.name
)

print("Total document chunks:", len(chunks))


# 4. Create local vector database

print("\nCreating vector database...")

DATABASE_PATH.mkdir(
    parents=True,
    exist_ok=True
)

client = chromadb.PersistentClient(
    path=str(DATABASE_PATH)
)

collection = client.get_or_create_collection(
    name="railway_regulations"
)


# 5. Generate embeddings in batches

print("\nGenerating embeddings...")

batch_size = 32

for start in range(0, len(chunks), batch_size):

    batch = chunks[start:start + batch_size]

    texts = [
        chunk["text"]
        for chunk in batch
    ]

    embeddings = model.encode(
        [
            f"passage: {text}"
            for text in texts
        ],
        show_progress_bar=False
    )

    # 6. Save documents, vectors and metadata

    collection.upsert(
        ids=[
            chunk["chunk_id"]
            for chunk in batch
        ],

        documents=texts,

        embeddings=embeddings.tolist(),

        metadatas=[
            {
                "source": chunk["source"],
                "page": chunk["page"],
                "document": "Real Decreto 664/2015"
            }
            for chunk in batch
        ]
    )

    print(
        f"Processed {min(start + batch_size, len(chunks))}"
        f" / {len(chunks)} chunks"
    )


# 7. Display database information

print("\nVector database completed!")

print(
    "Total stored documents:",
    collection.count()
)

print(
    "Database location:",
    DATABASE_PATH
)
