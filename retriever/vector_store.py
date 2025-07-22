# retreiver/vector_store.py

from langchain_community.vectorstores import FAISS
import os

def create_faiss_index(documents, embedder, save_path="vector_store/faiss_index"):
    db = FAISS.from_documents(documents, embedder)

    # Save the FAISS index
    os.makedirs(save_path, exist_ok=True)
    db.save_local(save_path)
    return db

def load_faiss_index(embedder, save_path="vector_store/faiss_index"):
    return FAISS.load_local(save_path, embedder, allow_dangerous_deserialization=True)

def get_retriever(embedder, save_path="vector_store/faiss_index"):
    db = load_faiss_index(embedder, save_path)
    return db.as_retriever(search_kwargs={"k": 5})

def retrieve_by_threshold(query, embedder, save_path="vector_store/faiss_index", k=20, threshold=0.4):
    db = load_faiss_index(embedder, save_path)

    docs_with_scores = db.similarity_search_with_relevance_scores(query, k=k)
    return [doc for doc, score in docs_with_scores if score >= threshold]