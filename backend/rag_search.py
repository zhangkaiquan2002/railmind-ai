
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


# 1. Define database path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_ROOT / "data" / "chroma_db"


# 2. Load embedding model

print("Loading embedding model...")

model = SentenceTransformer(
    "intfloat/multilingual-e5-small"
)


# 3. Connect to ChromaDB

print("Connecting to vector database...")

client = chromadb.PersistentClient(
    path=str(DATABASE_PATH)
)

collection = client.get_collection(
    name="railway_regulations"
)


# 4. Define search function

def search_railway_regulations(
    question,
    top_k=3
):
    """
    Search railway regulations using semantic similarity.
    """

    query_embedding = model.encode(
        [f"query: {question}"]
    )

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    search_results = []

    for i in range(len(results["ids"][0])):

        search_results.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "page": results["metadatas"][0][i]["page"],
            "distance": results["distances"][0][i]
        })

    return search_results


# 5. Test semantic search

if __name__ == "__main__":

    question = (
        "¿Qué es el Reglamento de Circulación Ferroviaria?"
    )

    print("\nSearching railway regulations...")

    results = search_railway_regulations(
        question,
        top_k=3
    )

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")

        print("Source:", result["source"])

        print("Page:", result["page"])

        print("Distance:", result["distance"])

        print("Text:")
        print(result["text"][:500])

    print("\nSemantic search completed!")
