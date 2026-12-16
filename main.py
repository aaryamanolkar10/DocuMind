from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from vector_store import store_chunks,reset_collection
from embeddings import generate_embeddings  
from cleaning import clean_text 

# Load PDF
loader = PyPDFLoader("data/sample.pdf")

# Extract documents
documents = loader.load()

# Display extracted information
print("Total pages:", len(documents))

for doc in documents:
    doc.page_content=clean_text(doc.page_content)

text_splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100) #initialize text splitter

reset_collection()

chunks=text_splitter.split_documents(documents) #actual splitting text

embeddings=generate_embeddings(chunks)

store_chunks(chunks,embeddings)
print("\nVERIFYING NEW DOCUMENT")
print("First chunk:")
print(chunks[0].page_content[:500])

print("\nTotal chunks:", len(chunks))


print("\nEmbedding generation completed!")
print("Total embeddings:", len(embeddings))
print("Dimensions per embedding:", len(embeddings[0]))