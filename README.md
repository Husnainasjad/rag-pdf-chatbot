# 📚 RAG PDF Chatbot

A Retrieval-Augmented Generation (RAG) based PDF Question Answering chatbot built from scratch using free tools and APIs. The application allows users to ask questions about a PDF document and receive context-aware answers grounded in the document's content.

## 🚀 Features

* 📄 Load and process PDF documents
* ✂️ Split PDFs into meaningful text chunks
* 🔍 Generate semantic embeddings using Jina AI Embedding API
* 🗄️ Store and retrieve vectors using Qdrant Cloud
* 🤖 Generate answers using Groq LLM API
* 💬 Interactive Streamlit user interface
* 🔎 Semantic search over PDF content
* ☁️ Cloud-hosted vector database
* 🆓 Built entirely using free tools and APIs

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Document Processing

* PyPDFLoader

### Chunking

* Custom Chunking Logic

### Embeddings

* Jina AI Embedding API

### Vector Database

* Qdrant Cloud

### Large Language Model (LLM)

* Groq API

### Version Control

* Git & GitHub

---

## 📂 Project Structure

```text
rag-pdf-chatbot/
│
├── Data/
│   └── PDF files
│
├── src/
│   ├── loader.py
│   ├── embeddings.py
│   ├── qdrant_db.py
│   ├── llm.py
│   ├── retriever.py
│   └── ingest.py
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## ⚙️ How It Works

```text
PDF
↓
Load PDF
↓
Split into Chunks
↓
Generate Embeddings
↓
Store Vectors in Qdrant Cloud
↓
User Question
↓
Generate Query Embedding
↓
Retrieve Relevant Chunks
↓
Send Context + Question to Groq
↓
Generate Answer
↓
Display Response
```

---

## 🔄 Workflow

### 1. Ingestion Phase

* Load PDF documents.
* Split the document into chunks.
* Generate embeddings using Jina AI.
* Upload embeddings to Qdrant Cloud.

### 2. Retrieval Phase

* Accept user questions.
* Convert questions into embeddings.
* Retrieve relevant chunks from Qdrant.

### 3. Generation Phase

* Pass retrieved context and the user query to Groq LLM.
* Generate a context-aware answer.

### 4. User Interaction

* Display answers through a Streamlit interface.

---

## 🎯 Learning Outcomes

Through this project, I learned:

* How Retrieval-Augmented Generation (RAG) works.
* PDF preprocessing and chunking strategies.
* Semantic embeddings and vector search.
* Integrating cloud vector databases.
* Using LLM APIs for answer generation.
* Building interactive applications with Streamlit.
* Debugging real-world AI application issues.
* Managing projects using Git and GitHub.

---

## 📌 Future Improvements

* PDF upload through the Streamlit UI.
* Chat history and conversational memory.
* Source citations with page numbers.
* Hybrid Search (BM25 + Vector Search).
* Advanced semantic reranking.
* Deployment on Streamlit Cloud.

---

## 🙌 Acknowledgements

This project was developed as a hands-on learning experience to understand the complete lifecycle of building a production-style RAG application using freely available tools and APIs.
