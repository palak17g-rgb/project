# 🎬 Movie Recommendation RAG Application

End-to-End Production Grade RAG Application using:

- Python 3.12
- Streamlit
- FAISS Vector Database
- HuggingFace Embeddings
- Groq Open Source LLM
- LangChain

---

# 🚀 Features

- Semantic Movie Search
- Retrieval-Augmented Generation
- Vector Similarity Search
- Open Source LLM using Groq
- Streamlit User Interface
- FAISS Vector Database

---

# 📦 Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Llama3 via Groq |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Vector DB | FAISS |
| Framework | LangChain |

---

# 📂 Project Structure

movie-rag-app/
│
├── app.py
├── ingest.py
├── requirements.txt
├── README.md
├── .env
├── IMDB-Movie-Data.csv
│
└── faiss_index/

---

# ⚙️ Installation

## 1. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Create .env File

```env
api_key=your_groq_api_key
```

---

# ▶️ Create FAISS Vector Database

Run:

```bash
python ingest.py
```

This creates:

```bash
faiss_index/
```

---

# ▶️ Run Streamlit Application

```bash
streamlit run app.py
```

---

# 💬 Example Queries

- Suggest best sci-fi movies
- Recommend thriller movies after 2010
- Best action movies
- Movies similar to Interstellar
- Recommend comedy family movies

---

# 🧠 Architecture

User Query
↓
Embedding Generation
↓
FAISS Similarity Search
↓
Context Retrieval
↓
Prompt Augmentation
↓
Groq LLM Generation
↓
Final Response

---

# 🔥 Recommended Groq Models

You can use:

- llama3-8b-8192
- llama3-70b-8192
- mixtral-8x7b-32768

---

# 🚀 Production Improvements

Future improvements:

- Hybrid Search
- Metadata Filtering
- Query Expansion
- Conversational Memory
- Reranking
- Streaming Responses
- Redis Cache
- Docker Deployment
- Kubernetes Deployment
- LangSmith Monitoring
- RAG Evaluation using RAGAS

---

# 📄 License

MIT