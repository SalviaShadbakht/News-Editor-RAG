# retriever/chunker.py

from typing import List, Dict
import nltk
nltk.download("punkt")
from nltk.tokenize import sent_tokenize
from langchain.schema import Document

def chunk_sentences_with_overlap(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100,
    max_back_sentences: int = 10,
) -> List[Dict]:
    """
    Split text into sentence-based chunks with character overlap.
    Prevents infinite loops even with edge-case inputs.
    """
    sentences = sent_tokenize(text)
    chunks = []
    i = 0
    total_sentences = len(sentences)
    seen_chunks = set()

    while i < total_sentences:
        current_chunk = ""
        chunk_start_char = None
        chunk_end_char = None
        start_i = i  # track index to detect stalling

        while i < total_sentences and len(current_chunk) + len(sentences[i]) <= chunk_size:
            if not current_chunk:
                chunk_start_char = text.find(sentences[i])
            current_chunk += sentences[i] + " "
            chunk_end_char = text.find(sentences[i], chunk_start_char) + len(sentences[i])
            i += 1

        chunk_content = current_chunk.strip()

        # Break if no progress (to prevent infinite loop)
        if start_i == i or not chunk_content or chunk_content in seen_chunks:
            break

        seen_chunks.add(chunk_content)
        chunks.append({
            "content": chunk_content,
            "start_char": chunk_start_char,
            "end_char": chunk_end_char,
        })

        # Backtrack for overlap
        overlap_chars = 0
        j = i - 1
        back_steps = 0
        while j >= 0 and overlap_chars < overlap and back_steps < max_back_sentences:
            overlap_chars += len(sentences[j]) + 1
            j -= 1
            back_steps += 1
        i = max(j + 1, 0)

    return chunks


def chunk_policy_docs(docs: List[Dict], chunk_size=500, overlap=100) -> List[Dict]:
    chunked = []
    for idx, doc in enumerate(docs):
        print(f"Chunking policy document {idx + 1}/{len(docs)}: {doc['source']}")
        chunks = chunk_sentences_with_overlap(doc["text"], chunk_size, overlap)
        for chunk in chunks:
            chunk["source"] = doc["source"]
            # chunked.append(chunk)
            chunked.append(Document(
                page_content=chunk["content"],
                metadata={"source": chunk["source"], "start_char": chunk["start_char"], "end_char": chunk["end_char"]}
        ))
    return chunked


def chunk_news_articles(articles: List[Dict], chunk_size=500, overlap=100) -> List[Dict]:
    chunked = []
    for idx, article in enumerate(articles):
        print(f"Chunking news article {idx + 1}/{len(articles)}: {article.get('content_id', 'unknown')}")
        if not article.get("body"):
            continue
        chunks = chunk_sentences_with_overlap(article["body"], chunk_size, overlap)
        for chunk in chunks:
            chunk["source"] = article.get("content_id", "unknown")
            # chunked.append(chunk)
            chunked.append(Document(
                page_content=chunk["content"],
                metadata={"source": "News Id: "+chunk["source"], "start_char": chunk["start_char"], "end_char": chunk["end_char"]}
            ))
    return chunked
