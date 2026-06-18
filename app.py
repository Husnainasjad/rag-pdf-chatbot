from src.embeddings import get_embeddings
from src.qdrant_db import search
from src.llm import generate_answer


def rerank(query, results):
    q_words = set(query.lower().split())

    scored = []

    for r in results:
        text = r.payload["text"].lower()
        score = sum(1 for w in q_words if w in text)
        scored.append((score, r))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [r for _, r in scored]


while True:
    question = input("\nAsk: ")

    query_emb = get_embeddings([question])[0]

    results = search(query_emb, limit=10)

    results = rerank(question, results)

    contexts = [r.payload["text"] for r in results[:5]]

    answer = generate_answer(question, contexts)

    print("\nANSWER:\n", answer)