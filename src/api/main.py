from fastapi import FastAPI
from pydantic import BaseModel
from src.retrieval.retriever import retrieve_multimodal
from src.generation.generator import generate_answer

app = FastAPI(title="Multimodal RAG API")


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5


class QueryResponse(BaseModel):
    answer: str
    sources: list


@app.post("/query", response_model=QueryResponse)
def query_rag(request: QueryRequest):
    """
    Multimodal RAG endpoint:
    1. Retrieve multimodal context
    2. Generate grounded answer
    3. Return JSON response
    """

    contexts = retrieve_multimodal(request.query, top_k=request.top_k)

    result = generate_answer(request.query, contexts)

    return result