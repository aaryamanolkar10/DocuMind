
# ✦ DocuMind – Multi-Document RAG Assistant

DocuMind is a full-stack Retrieval-Augmented Generation (RAG) application that allows users to upload multiple PDF documents, ask natural-language questions, and receive AI-generated answers based on the content of their documents.

The application combines semantic search, vector databases, embeddings and Large Language Models (LLMs) to provide context-aware answers with source attribution.

---

## 🚀 Features

- Upload multiple PDF documents.
- Extract and clean PDF text.
- Split documents into overlapping text chunks.
- Generate semantic embeddings using Hugging Face.
- Store document embeddings in ChromaDB.
- Perform semantic similarity search.
- Ask natural-language questions across multiple documents.
- Generate context-aware answers using an LLM.
- Display retrieved document names and page numbers.
- Render formatted Markdown responses.
- Evaluate retrieval performance and response latency.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Frontend Tooling | Vite |
| Styling | CSS |
| Backend | Python |
| API Framework | FastAPI |
| PDF Processing | PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |
| Embeddings | Hugging Face |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| LLM Integration | Configured LLM provider |
| Evaluation | Python |

---

## 🏗️ System Architecture

```text
                  USER
                    |
                    v
             REACT FRONTEND
                    |
          Upload PDF / Ask Question
                    |
                    v
              FASTAPI BACKEND
                    |
          +---------+----------+
          |                    |
          v                    v
    DOCUMENT UPLOAD       QUESTION INPUT
          |                    |
          v                    v
      PDF LOADER         QUERY EMBEDDING
          |                    |
          v                    v
     TEXT CLEANING       CHROMADB SEARCH
          |                    |
          v                    v
    TEXT CHUNKING       RETRIEVED CHUNKS
          |                    |
          v                    v
    DOCUMENT EMBEDDINGS   CONTEXT BUILDING
          |                    |
          v                    v
       CHROMADB             LLM
                               |
                               v
                         GENERATED ANSWER
                               |
                               v
                         SOURCE ATTRIBUTION
                               |
                               v
                         REACT FRONTEND
```

---

## 📂 Project Structure

```text
RAG-project/
│
├── api.py
├── main.py
├── rag_pipeline.py
├── cleaning.py
├── embeddings.py
├── vector_store.py
├── search.py
├── llm.py
├── evaluate.py
│
├── chroma_db/
├── data/
│
└── frontend/
    ├── index.html
    ├── package.json
    ├── package-lock.json
    │
    └── src/
        ├── App.jsx
        ├── App.css
        └── main.jsx
```

*Note: Local database files, confidential PDFs, virtual environments and credentials should not be committed to GitHub.*

---

## ⚙️ How It Works

### 1. Document Ingestion

When a user uploads a PDF:

1. React sends the PDF to the FastAPI backend.
2. PyPDFLoader extracts the document content.
3. Extracted text is cleaned using a custom cleaning function.
4. RecursiveCharacterTextSplitter divides the text into smaller chunks.
5. Each chunk is converted into a numerical embedding.
6. Embeddings and metadata are stored in ChromaDB.

**Chunking configuration:**
- Chunk size: 500 characters
- Chunk overlap: 100 characters

### 2. Embedding Generation

The project uses:

`sentence-transformers/all-MiniLM-L6-v2`

The Hugging Face embedding integration generates vector representations of document chunks and user queries.

These embeddings allow semantically similar content to be retrieved even when the query does not contain the exact words present in the document.

### 3. Vector Storage and Retrieval

ChromaDB is used as a persistent vector database.

Each document receives a unique document ID, and each chunk receives a unique ID to prevent chunks from different uploads from overwriting one another.

When a user asks a question:

1. The question is converted into an embedding.
2. ChromaDB performs similarity search.
3. The top 5 relevant chunks are retrieved.
4. Retrieved content is combined into a context.

### 4. Answer Generation

The retrieved context and original question are passed to the configured LLM.

The LLM generates an answer using the retrieved document information.

The response includes:
- Generated answer
- Source document names
- Page numbers
- Retrieval distances

### 5. Frontend Integration

The React frontend communicates with FastAPI through REST APIs.

Users can upload documents, ask questions and view generated responses directly through the web interface.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend status |
| POST | `/upload` | Upload and process PDF documents |
| POST | `/ask` | Ask questions about uploaded documents |

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

---

## 📊 Performance Evaluation

An initial evaluation was conducted using a five-question test dataset to measure retrieval performance and response latency.

### Initial Benchmark Results

| Metric | Result |
|---|---:|
| Precision@5 | 0.80 |
| Source Recall@5 | 1.00 |
| Mean Reciprocal Rank (MRR) | 0.85 |
| Average Retrieval Latency | 0.0322 seconds |
| Average Answer Generation Latency | 0.7493 seconds |

### Understanding the Metrics

**Precision@5:** Measures the proportion of retrieved chunks belonging to the expected source documents.

**Source Recall@5:** Measures whether the expected source documents were represented in the retrieved results.

**Mean Reciprocal Rank:** Measures how highly the first relevant retrieved result is ranked.

**Retrieval Latency:** Measures the time required to retrieve relevant chunks from the vector database.

**Answer Generation Latency:** Measures the time required for the LLM to generate an answer.

### Evaluation Limitations

These are preliminary results from a small five-question evaluation dataset.

Source-level relevance was used as a proxy for chunk relevance. Therefore, these results should not be interpreted as definitive retrieval accuracy or answer accuracy.

A larger manually annotated evaluation dataset would be required for more rigorous benchmarking.

---

## 🧪 Development Journey

The project was developed incrementally through the following stages.

### Phase 1 – Building the Core RAG Pipeline

- Implemented PDF loading using PyPDFLoader.
- Added text cleaning functionality.
- Implemented recursive text chunking.
- Integrated Hugging Face embeddings.
- Configured persistent ChromaDB storage.
- Implemented semantic retrieval.
- Integrated LLM-based answer generation.

### Phase 2 – Developing the Frontend

- Created a React application using Vite.
- Designed the document upload interface.
- Developed the chat interface.
- Added document listing.
- Added loading and error states.
- Integrated Markdown response rendering.

### Phase 3 – Backend Development

- Integrated FastAPI.
- Created PDF upload endpoint.
- Created question-answering endpoint.
- Connected React with Python through REST APIs.
- Implemented CORS configuration.
- Added temporary PDF handling.

### Phase 4 – Multi-Document Support

- Implemented unique document IDs.
- Implemented unique chunk IDs.
- Removed collection resetting from normal upload operations.
- Enabled multiple PDFs to coexist in ChromaDB.
- Tested retrieval across different documents.

### Phase 5 – Source Attribution

- Returned source filenames.
- Returned page numbers.
- Included vector retrieval distances.
- Displayed retrieved sources alongside generated answers.

### Phase 6 – Performance Evaluation

- Created an initial evaluation dataset.
- Implemented Precision@K.
- Implemented source-level Recall@K.
- Implemented Mean Reciprocal Rank.
- Measured retrieval latency.
- Measured answer-generation latency.
- Compared Top-3 and Top-5 retrieval configurations.

---

## ▶️ Running the Project Locally

### Prerequisites

- Python
- Node.js and npm
- Git
- Required LLM API credentials/configuration

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install fastapi uvicorn python-multipart
```

Install the remaining dependencies used by the project, including ChromaDB, LangChain integrations and Hugging Face embeddings.

### 4. Configure Environment Variables

Configure the API credentials required by `llm.py`.

Never commit API keys or confidential credentials.

### 5. Start the Backend

From the main project directory:

```bash
python -m uvicorn api:app --reload
```

Backend:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Frontend

Open a new terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL provided by Vite:

`http://localhost:5173`

Both frontend and backend servers must remain running.

---

## 🔐 Security Considerations

- API credentials must be stored in environment variables.
- `.env` files should not be committed.
- Confidential documents should not be uploaded to public repositories.
- ChromaDB local storage should be excluded from Git.
- Production deployment should include authentication and appropriate file validation.
- Review the configured LLM provider's data-handling policy before processing confidential documents.

---

## 🔮 Future Improvements

- Larger manually annotated evaluation dataset.
- Improved retrieval ranking and relevance filtering.
- Better chunk selection and context optimization.
- Document deletion and management.
- Persistent conversation history.
- User authentication.
- Improved error handling.
- Cloud deployment.
- Automated testing.
- More extensive performance benchmarking.

---

## 🎯 Project Objective

The objective of DocuMind is to demonstrate how Retrieval-Augmented Generation can be used to build an intelligent document assistant that combines semantic search with Large Language Models.

The project demonstrates practical implementation of full-stack development, REST API integration, document processing, embedding generation, vector databases, semantic retrieval and AI-powered question answering.

---

**DocuMind – Turning Documents into Conversations.**
