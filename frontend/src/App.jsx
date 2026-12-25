import remarkGfm from 'remark-gfm';
import ReactMarkdown from 'react-markdown';
import { useState } from 'react';
import './App.css';

const API_URL = 'http://127.0.0.1:8000';

function App() {
  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState('');
  const [uploading, setUploading] = useState(false);
  const [asking, setAsking] = useState(false);
  const [error, setError] = useState('');

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('Please upload a PDF file.');
      return;
    }

    setUploading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${API_URL}/upload`, {
        method: 'POST',
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Upload failed');
      }

      setDocuments(prev => [...prev, data]);
    } catch (err) {
      setError(err.message);
    } finally {
      setUploading(false);
      e.target.value = '';
    }
  };

  const handleAsk = async () => {
    if (!question.trim() || asking) return;

    const currentQuestion = question.trim();

    setMessages(prev => [
      ...prev,
      { role: 'user', text: currentQuestion }
    ]);

    setQuestion('');
    setAsking(true);
    setError('');

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: currentQuestion
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Question failed');
      }

      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          text: data.answer,
          sources: data.sources
        }
      ]);

    } catch (err) {
      setError(err.message);
    } finally {
      setAsking(false);
    }
  };

  return (
    <div className="app">

      <aside className="sidebar">
        <h2>✦ DocuMind</h2>
        <p className="subtitle">AI Document Assistant</p>

        <div className="upload-section">
          <h3>Your Documents</h3>

          <label className="upload-btn">
            {uploading ? 'Processing PDF...' : '+ Upload PDF'}
            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={handleUpload}
              hidden
              disabled={uploading}
            />
          </label>

          {documents.map((doc, index) => (
            <div className="file-item" key={doc.document_id || index}>
              📄 {doc.filename}
              <small>
                {doc.pages} pages · {doc.chunks} chunks
              </small>
            </div>
          ))}
        </div>

        <div className="sidebar-footer">
          Powered by RAG
        </div>
      </aside>

      <main className="main">

        <header>
          <h2>Document Chat</h2>
          <span className="status">
            ● {asking ? 'Thinking...' : uploading ? 'Processing...' : 'Ready'}
          </span>
        </header>

        <section className="chat-area">

          {messages.length === 0 && (
            <div className="welcome">
              <div className="welcome-icon">✦</div>
              <h1>Ask your documents anything.</h1>
              <p>
                Upload a PDF and start asking questions.
                I'll find relevant information and generate answers.
              </p>
            </div>
          )}

          {messages.map((msg, index) => (
            <div className="message" key={index}>
              <strong>
                {msg.role === 'user' ? 'You' : 'DocuMind'}
              </strong>

              <div className="markdown-content">
  <ReactMarkdown remarkPlugins={[remarkGfm]}>
  {msg.text}
</ReactMarkdown>
</div>

              {msg.sources && (
                <div className="sources">
                  <strong>Retrieved Sources</strong>

                  {msg.sources.map((source, i) => (
                    <div className="source-item" key={i}>
                      📄 {source.filename}
                      <span>
                        Page {source.page} · Distance: {source.distance}
                      </span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}

          {asking && (
            <div className="message">
              DocuMind is generating your answer...
            </div>
          )}

        </section>

        {error && (
          <p className="error">{error}</p>
        )}

        <div className="input-area">
          <input
            type="text"
            placeholder={
              documents.length
                ? 'Ask a question about your documents...'
                : 'Upload a PDF to get started...'
            }
            value={question}
            onChange={e => setQuestion(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && handleAsk()}
          />

          <button
            onClick={handleAsk}
            disabled={asking || !question.trim()}
          >
            {asking ? '...' : 'Ask ↗'}
          </button>
        </div>

        <p className="disclaimer">
          AI-generated responses may contain errors. Verify important information.
        </p>

      </main>
    </div>
  );
}

export default App;
