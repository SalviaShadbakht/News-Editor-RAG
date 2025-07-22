# scripts/ build_vectorstore.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from retriever.loader import load_policy_docs, load_news_articles
from retriever.chunker import chunk_policy_docs, chunk_news_articles
from utils.save_chunks import save_chunks_jsonl

from retriever.embedder import embed_chunks

from retriever.embedder import get_hf_embedder
from retriever.vector_store import create_faiss_index

if __name__=="__main__":

    policy_docs = load_policy_docs("data/raw/policy_docs")
    news_articles = load_news_articles("data/raw/news-dataset.json")

    policy_chunks = chunk_policy_docs(policy_docs)
    news_chunks = chunk_news_articles(news_articles)
    all_chunks = policy_chunks + news_chunks

    save_chunks_jsonl(all_chunks,"data/processed/chunks.jsonl")

    # Embed
    embedded_chunks = embed_chunks(all_chunks)

    # Save to file (same save_chunks_jsonl will work)
    save_chunks_jsonl(embedded_chunks, "data/processed/embedded_chunks.jsonl")

    embedder = get_hf_embedder()
    vector_store = create_faiss_index(embedded_chunks, embedder,"vector_store/faiss_index")

    print("Faiss vector store created!")
