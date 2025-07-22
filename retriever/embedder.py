# retriever/embedder.py

from sentence_transformers import SentenceTransformer
from langchain.schema import Document
from langchain_huggingface import HuggingFaceEmbeddings


# Load a sentence transformer model (you can change the model name)
model = SentenceTransformer('all-MiniLM-L6-v2')

def embed_chunks(documents: list[Document]) -> list[Document]:
    texts = [doc.page_content for doc in documents]
    embeddings = model.encode(texts, show_progress_bar=True)

    for doc, emb in zip(documents, embeddings):
        doc.metadata["embedding"] = emb.tolist()

    return documents


def get_hf_embedder():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
