import streamlit as st
from src.embeddings import get_embeddings
from src.qdrant_db import search
from src.llm import generate_answer

st.set_page_config(page_title="PDF Chatbot", page_icon="📚")

st.title("📚 RAG PDF Chatbot")
st.write("Ask questions from your indexed PDF")

question = st.text_input("Ask a question:")

if st.button("Ask") and question:
    with st.spinner("Searching..."):
        query_emb = get_embeddings([question])[0]

        results = search(query_emb, limit=5)

        contexts = [r.payload["text"] for r in results]

        answer = generate_answer(question, contexts)

    st.subheader("Answer")
    st.write(answer)