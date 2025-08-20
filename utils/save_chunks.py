#utils/save_chunks.py

import json
from langchain.schema import Document

def save_chunks_jsonl(chunks, path="data/processed/chunks.jsonl", verbose=True):
    from pathlib import Path
    Path(path).parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        for doc in chunks:
            f.write(json.dumps({
                "text": doc.page_content,
                "metadata": doc.metadata
            }, ensure_ascii=False) + "\n")

    if verbose:
        print(f"✅ Saved {len(chunks)} Document chunks to {path}")
