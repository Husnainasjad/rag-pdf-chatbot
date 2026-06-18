from src.loader import load_pdf, split_documents
from src.embeddings import get_embeddings
from src.qdrant_db import create_collection, upload_chunks


documents = load_pdf("Data/andrew-ng-machine-learning-yearning.pdf")
chunks = split_documents(documents)

print("Total Chunks:", len(chunks))

create_collection()

batch_size = 10

for i in range(0, len(chunks), batch_size):
    batch = chunks[i:i+batch_size]

    texts = [b["text"] for b in batch]
    embeddings = get_embeddings(texts)

    upload_chunks(batch, embeddings)

    print(f"Uploaded {min(i+batch_size, len(chunks))}/{len(chunks)}")

print("INGESTION DONE ✅")