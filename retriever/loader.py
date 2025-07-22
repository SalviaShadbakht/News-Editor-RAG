# retriever/loader.py

import os
import json

# --- Load Policy Documents ---
def load_policy_docs(path="data/raw/policy_docs"):
    all_docs = []
    for fname in os.listdir(path):
        if fname.endswith(".txt"):
            with open(os.path.join(path, fname), "r", encoding="utf-8") as f:
                content = f.read()
                all_docs.append({
                    "text": content,
                    "source": fname
                })
    return all_docs

# --- Load News Articles ---
def load_news_articles(json_path="data/raw/news-dataset.json"):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Return list of dicts with all metadata for each article with body
    return [item for item in data if item.get("body")]
