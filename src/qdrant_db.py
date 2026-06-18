import os
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from dotenv import load_dotenv

load_dotenv()

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)


def create_collection():
    collections = client.get_collections().collections
    names = [c.name for c in collections]

    if "pdf_chatbot" not in names:
        client.create_collection(
            collection_name="pdf_chatbot",
            vectors_config=VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        )


def upload_chunks(chunks, embeddings):
    points = []

    for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
        points.append(
            PointStruct(
                id=i,
                vector=emb,
                payload={
                    "text": chunk["text"],
                    "page": chunk["metadata"].get("page", 0)
                }
            )
        )

    client.upsert(
        collection_name="pdf_chatbot",
        points=points
    )


def search(query_embedding, limit=5):
    return client.query_points(
        collection_name="pdf_chatbot",
        query=query_embedding,
        limit=limit,
        with_payload=True
    ).points

def delete_collection():
    client.delete_collection("pdf_chatbot")
    print("Collection deleted")