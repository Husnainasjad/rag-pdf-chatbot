from langchain_community.document_loaders import PyPDFLoader


def load_pdf(path):
    loader = PyPDFLoader(path)
    return loader.load()


def split_documents(documents):
    chunks = []

    chunk_size = 1200
    overlap = 300

    for doc in documents:
        text = doc.page_content
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            # Chhote useless chunks skip kar do
            if len(chunk_text) >= 200:
                chunks.append({
                    "text": chunk_text,
                    "metadata": doc.metadata
                })

            start += chunk_size - overlap

    return chunks