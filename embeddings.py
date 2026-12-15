from langchain_huggingface import HuggingFaceEmbeddings

#initialize the model
embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

#write a reusable function for generating embeddings
def generate_embeddings(chunks):

    chunks_text=[chunk.page_content for chunk in chunks]

    vectors=embedding_model.embed_documents(chunks_text)

    return vectors

#embedding for user query
def generate_query_embedding(query):

    vector=embedding_model.embed_query(query)

    return vector