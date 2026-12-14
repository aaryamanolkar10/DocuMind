
import chromadb

# Connect to existing database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Access existing collection
collection = client.get_collection(
    name="rag-documents"
)

# Get all stored records
results = collection.get(
    include=["documents", "embeddings", "metadatas"]
)

print("\n========== CHROMADB INSPECTION ==========")

print("Total records:", collection.count())

for i in range(len(results["ids"])):

    print(f"\nRecord {i + 1}")
    print("ID:", results["ids"][i])
    print("Document:", results["documents"][i])
    print("Metadata:", results["metadatas"][i])
    print("Embedding dimensions:", len(results["embeddings"][i]))
    print("First 10 vector values:", results["embeddings"][i][:10])

print("\n=========================================")
