from src.qdrant_db import search


def retrieve(query_embedding):
    results = client.query_points(
    collection_name="pdf_chatbot",
    query=query_embedding,
    limit=10,   # increase
    with_payload=True
)