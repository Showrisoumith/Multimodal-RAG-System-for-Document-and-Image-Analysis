from src.embeddings.model_loader import embed_text
from src.vector_store.chroma_manager import query_index


def retrieve_multimodal(query: str, top_k: int = 5):
    """
    Retrieve top-k multimodal chunks for a text query.
    Returns list of metadata dictionaries.
    """

    # Convert query to embedding
    query_embedding = embed_text(query)

    # Query ChromaDB
    results = query_index(query_embedding, n_results=top_k)

    retrieved_chunks = []

    if results and "metadatas" in results:
        for meta in results["metadatas"][0]:
            retrieved_chunks.append(meta)

    return retrieved_chunks