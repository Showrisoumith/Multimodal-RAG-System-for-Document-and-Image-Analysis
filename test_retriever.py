from src.retrieval.retriever import retrieve_multimodal

query = "certificate completion date"

results = retrieve_multimodal(query, top_k=5)

print("\nRetrieved Results:\n")

for r in results:
    print(
        f"type={r.get('type')}, "
        f"page={r.get('page')}, "
        f"source={r.get('source')}, "
        f"content_preview={str(r.get('content'))[:60]}"
    )
