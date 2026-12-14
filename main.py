from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from vector_store import store_chunks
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

chunks=text_splitter.split_documents(documents) #actual splitting text

embeddings=generate_embeddings(chunks)

store_chunks(chunks,embeddings)

print("\nTotal chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print("Content:", chunk.page_content[:200])
    print("Length:", len(chunk.page_content))
    print("Metadata:", chunk.metadata)

print("\nEmbedding generation completed!")
print("Total embeddings:", len(embeddings))
print("Dimensions per embedding:", len(embeddings[0]))