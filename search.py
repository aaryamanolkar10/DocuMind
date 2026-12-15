
from embeddings import generate_query_embedding
from vector_store import search_chunks

# Take input from user
query = input("\nEnter your question: ")

# Generate embedding for the query
query_embedding = generate_query_embedding(query)

# Retrieve top 3 relevant chunks
results = search_chunks(query_embedding, n_results=3)

# Display retrieved results
print("\n========== SEARCH RESULTS ==========")

for i in range(len(results["documents"][0])):

    print(f"\nResult {i + 1}")

    print("Document:")
    print(results["documents"][0][i])

    print("\nMetadata:")
    print(results["metadatas"][0][i])

    print("\nDistance:")
    print(results["distances"][0][i])

    print("-----------------------------------")
