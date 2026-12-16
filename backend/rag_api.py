
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.rag_search import search_railway_regulations


app = FastAPI(
    title="RailMind AI RAG Service",
    description="Railway Regulation Search API",
    version="1.0.0"
)


class SearchRequest(BaseModel):
    question: str
    top_k: int = 3


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RailMind AI RAG"
    }


@app.post("/search")
def search(request: SearchRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    if not 1 <= request.top_k <= 10:
        raise HTTPException(
            status_code=400,
            detail="top_k must be between 1 and 10"
        )

    try:
        results = search_railway_regulations(
            request.question,
            top_k=request.top_k
        )

        return {
            "question": request.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
