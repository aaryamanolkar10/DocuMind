
import time
from statistics import mean

from embeddings import generate_query_embedding
from vector_store import search_chunks
from llm import generate_answer


# Evaluation questions and their expected source documents
test_dataset = [
    {
        "question": "How do photovoltaic panels generate electricity?",
        "expected_sources": ["solar_energy_overview.pdf"]
    },
    {
        "question": "What are the limitations of solar energy?",
        "expected_sources": ["solar_energy_overview.pdf"]
    },
    {
        "question": "What are the major renewable energy sources?",
        "expected_sources": ["renewable_energy_sample.pdf"]
    },
    {
        "question": "Why does solar energy require storage or backup generation?",
        "expected_sources": ["solar_energy_overview.pdf"]
    },
    {
        "question": "What are the benefits and challenges of solar power?",
        "expected_sources": ["solar_energy_overview.pdf"]
    }
]

K = 5

precision_scores = []
recall_scores = []
mrr_scores = []
retrieval_times = []
response_times = []


print("\n========== RAG EVALUATION ==========\n")

for i, test in enumerate(test_dataset, 1):

    question = test["question"]
    expected = set(test["expected_sources"])

    # Measure retrieval latency
    start = time.perf_counter()

    query_embedding = generate_query_embedding(question)

    results = search_chunks(
        query_embedding,
        n_results=K
    )

    retrieval_time = time.perf_counter() - start

    retrieval_times.append(retrieval_time)

    retrieved_docs = results["documents"][0]
    metadata = results["metadatas"][0]

    retrieved_sources = [
        item.get("source", "Unknown")
        for item in metadata
    ]

    # Source-level relevance proxy for retrieved chunks
    relevant_hits = [
        source in expected
        for source in retrieved_sources
    ]

    precision = (
        sum(relevant_hits) / len(relevant_hits)
        if relevant_hits else 0
    )

    # Coverage of expected source documents
    covered_sources = set(retrieved_sources) & expected

    recall = len(covered_sources) / len(expected)

    # Mean Reciprocal Rank
    reciprocal_rank = 0

    for rank, is_relevant in enumerate(relevant_hits, 1):
        if is_relevant:
            reciprocal_rank = 1 / rank
            break

    precision_scores.append(precision)
    recall_scores.append(recall)
    mrr_scores.append(reciprocal_rank)

    # Measure complete answer-generation latency
    context = "\n\n".join(retrieved_docs)

    start = time.perf_counter()

    answer = generate_answer(question, context)

    response_time = time.perf_counter() - start

    response_times.append(response_time)

    print(f"\nTest {i}: {question}")
    print("Expected sources:", expected)
    print("Retrieved sources:", retrieved_sources)
    print(f"Precision@{K}: {precision:.2f}")
    print(f"Source Recall@{K}: {recall:.2f}")
    print(f"MRR: {reciprocal_rank:.2f}")
    print(f"Retrieval latency: {retrieval_time:.3f}s")
    print(f"Answer generation latency: {response_time:.3f}s")


print("\n========== FINAL RESULTS ==========")

print(f"Average Precision@{K}: {mean(precision_scores):.4f}")
print(f"Average Source Recall@{K}: {mean(recall_scores):.4f}")
print(f"Mean Reciprocal Rank: {mean(mrr_scores):.4f}")
print(f"Average Retrieval Latency: {mean(retrieval_times):.4f}s")
print(f"Average Answer Generation Latency: {mean(response_times):.4f}s")

print("\nEvaluation completed!")
