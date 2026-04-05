# 🤖 Andhika CV Assistant

AI-powered chatbot that answers questions about my professional experience using Retrieval-Augmented Generation (RAG).

---

## 📌 Overview

This project is a **CV-aware chatbot** that can answer questions like:

* “What is his experience in backend engineering?”
* “Which company did he start his career with?”
* “What technologies has he used?”
* “What did he do at CIMB Niaga?”

The system retrieves relevant parts of my CV and generates accurate answers using an LLM.

---

## 🧠 Architecture

```
CV (cv.txt)
   ↓
Chunking (Text Splitter)
   ↓
Embeddings (OpenAI)
   ↓
Vector Store (FAISS)
   ↓
User Query
   ↓
Semantic Retrieval
   ↓
LLM (Chat Model)
   ↓
Answer
```

---

## ⚙️ Tech Stack

* Python
* LangChain (RAG pipeline)
* OpenAI API (LLM + Embeddings)
* FAISS (Vector database)
* dotenv (environment management)

---

## 🚀 Features

* ✅ CV-based question answering
* ✅ Retrieval-Augmented Generation (RAG)
* ✅ Semantic search using embeddings
* ✅ Strict answer grounding (no hallucination)
* ✅ Local vector database (FAISS)
* ✅ Simple CLI chatbot

---

## 📂 Project Structure

```
cv-rag-assistant/
│
├── cv.txt              # CV data (LLM-optimized)
├── index.py            # Build vector index
├── chat.py             # Chatbot interface
├── requirements.txt
├── .env                # API key (not committed)
└── README.md
```

---

## ⚡ Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/megzgambino/cv-rag-assistant
cd cv-rag-assistant
```

---

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Set environment variables

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

### 5. Build vector index

```
python index.py
```

---

### 6. Run chatbot

```
python chat.py
```

---

## 💬 Example Usage

```
You: What is his current role?
Bot: Senior Software Engineer at OCBC Group

You: Which company did he start his career with?
Bot: Angkasa Pura I

You: What did he do at JULO?
Bot: Built backend microservices using Go and Python...
```

---

## 🧠 Key Learnings

* RAG systems depend more on **data structure and retrieval quality** than model choice
* Proper chunking and CV formatting significantly improve accuracy
* Combining semantic search with clear prompting reduces hallucinations

---

## 🔒 Security Note

FAISS index loading uses:

```
allow_dangerous_deserialization=True
```

This is safe because:

* The index is generated locally
* No external or untrusted files are loaded

---

## 🚧 Future Improvements

* Web UI (ChatGPT-style interface)
* Streaming responses
* Hybrid search (vector + keyword)
* Structured CV (JSON-based retrieval)
* Deployment (Vercel / Docker)

---

## ⭐️ If you find this useful

Feel free to star the repo or fork it!
