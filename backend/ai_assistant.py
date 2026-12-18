
def ask_railway_assistant(question):
    from backend.rag_search import search_railway_regulations

    results = search_railway_regulations(question, top_k=3)

    if not results:
        return {
            "question": question,
            "answer": "No relevant railway regulation documents were found.",
            "sources": []
        }

    answer_parts = [
        "This is a simulated answer based on retrieved railway documents.",
        "",
        "Relevant information:"
    ]

    sources = []

    for index, result in enumerate(results, start=1):
        answer_parts.append(
            f"\n[{index}] Page {result['page']}:\n"
            f"{result['text'][:700]}"
        )

        sources.append({
            "source": result["source"],
            "page": result["page"],
            "distance": result["distance"]
        })

    answer_parts.append(
        "\n\nNote: This is an automated document excerpt, "
        "not verified operational or safety advice."
    )

    return {
        "question": question,
        "answer": "\n".join(answer_parts),
        "sources": sources
    }
