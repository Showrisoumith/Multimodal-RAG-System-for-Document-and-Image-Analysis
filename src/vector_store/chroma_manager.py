import chromadb

CHROMA_DIR = "chroma_db"

# Correct persistent client
client = chromadb.PersistentClient(path=CHROMA_DIR)

collection = client.get_or_create_collection(name="multimodal_rag")


def add_to_index(embedding, metadata, doc_id):
    collection.add(
        embeddings=[embedding.tolist()],
        metadatas=[metadata],
        ids=[doc_id]
    )


def query_index(query_embedding, n_results=5):
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results
    )
    return results