# retriever/analyze_sentence_lengths.py

import nltk
import matplotlib.pyplot as plt

from loader import load_policy_docs, load_news_articles

nltk.download("punkt")
from nltk.tokenize import sent_tokenize

# --- Split to Sentences and Analyze Lengths ---
def analyze_sentences(docs):
    lengths = []
    for doc in docs:
        sentences = sent_tokenize(doc)
        lengths += [len(s) for s in sentences]
    return lengths

# --- Main Run ---
if __name__ == "__main__":

    policy_docs = load_policy_docs("data/raw/policy_docs")
    news_articles = load_news_articles("data/raw/news-dataset.json")
    
    # Extract text safely from both
    policy_texts = [
        doc["text"] for doc in policy_docs
        if isinstance(doc, dict) and "text" in doc and isinstance(doc["text"], str)
    ]

    news_bodies = [
        article["body"] for article in news_articles
        if isinstance(article, dict) and "body" in article and isinstance(article["body"], str)
    ]

    print("Loaded", len(policy_docs), "policy docs")
    print("Loaded", len(news_bodies), "news articles")

    all_lengths = analyze_sentences(policy_texts + news_bodies)

    print(f"\nSentence Statistics:")
    print(f"Total sentences: {len(all_lengths)}")
    print(f"Min length: {min(all_lengths)} chars")
    print(f"Max length: {max(all_lengths)} chars")
    print(f"Average: {sum(all_lengths) // len(all_lengths)} chars")

    all_lengths.sort()
    print(f"Median: {all_lengths[len(all_lengths)//2]} chars")
    print(f"95th percentile: {all_lengths[int(len(all_lengths)*0.95)]} chars")

    # Optional: Plot Histogram
    plt.hist(all_lengths, bins=50, color='skyblue')
    plt.title("Distribution of Sentence Lengths (Characters)")
    plt.xlabel("Sentence Length (characters)")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.show()
