import chromadb

#initialize chroma
client=chromadb.PersistentClient(path="./chroma_db")

#create a collection
collection=client.get_or_create_collection(name="rag-documents")

#store chunks and embeddings
def store_chunks(chunks,embeddings):
    ids=[f"chunk-{i}" for i in range (len(chunks))]

    documents=[chunk.page_content for chunk in chunks]

    metadatas=[]

    for chunk in chunks:
        metadata={
            key:value
            for key,value in chunk.metadata.items()
            if isinstance(value,(str,int,float,bool))
        }
        metadatas.append(metadata)

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    print("Vector storage completed!")
    print("Total records stored:", collection.count())

def search_chunks(query_embedding,n_results=3):

    results=collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=["documents","metadatas","distances"]
    )

    return results