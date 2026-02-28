from src.retrieval.retriever import retrieve_multimodal
from src.generation.generator import generate_answer

query = "What does the certificate say?"

contexts = retrieve_multimodal(query, top_k=5)

result = generate_answer(query, contexts)

print("\nANSWER:\n")
print(result["answer"])

print("\nSOURCES:\n")
for s in result["sources"]:
    print(s)
