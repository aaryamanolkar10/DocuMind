from embeddings import generate_query_embedding
from vector_store import search_chunks
from llm import generate_answer

def ask_question(question):

    # Step 1: Generate query embedding
    query_embedding = generate_query_embedding(question)

    # Step 2: Retrieve relevant chunks
    results = search_chunks(query_embedding, n_results=3)

    # Step 3: Extract retrieved documents
    retrieved_chunks = results["documents"][0]

    # Step 4: Combine chunks into context
    context = "\n\n".join(retrieved_chunks)

    # Step 5: Generate answer using LLM
    answer = generate_answer(question, context)

    return answer

if __name__ == "__main__":

    question = input("\nAsk your question: ")

    answer = ask_question(question)

    print("\n========== RAG ANSWER ==========")
    print(answer)