from src.retrieval.retriever import retrieve_multimodal
from src.generation.generator import generate_answer

# Test queries with expected document source
test_cases = [
    {
        "query": "Who completed the course?",
        "expected_doc": "sample.pdf"
    },
    {
        "query": "What is the course name?",
        "expected_doc": "sample.pdf"
    },
    {
        "query": "What visual content is present?",
        "expected_doc": "sample.pdf"
    }
]


def hit_at_k(query, expected_doc, k=3):
    results = retrieve_multimodal(query, top_k=k)
    retrieved_docs = [r["source"] for r in results]
    return int(expected_doc in retrieved_docs)


def evaluate_retrieval():
    hits = []

    for case in test_cases:
        hit = hit_at_k(case["query"], case["expected_doc"])
        hits.append(hit)

    hit_rate = sum(hits) / len(hits)
    print(f"Hit@3: {hit_rate:.2f}")


def evaluate_end_to_end():
    print("\nEnd-to-End Multimodal RAG Test:\n")

    query = "What does the certificate say?"

    contexts = retrieve_multimodal(query, top_k=5)
    result = generate_answer(query, contexts)

    print("Query:", query)
    print("\nAnswer:\n", result["answer"])
    print("\nSources:\n", result["sources"])


if __name__ == "__main__":
    print("Running Retrieval Evaluation...")
    evaluate_retrieval()

    evaluate_end_to_end()
