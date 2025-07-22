# 📰 CBC Editorial ChatBot

A conversational assistant that answers questions based on CBC policies and articles using LangChain, FAISS, and local embedding models.

---

## 🔧 Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/cbc-editorial-chatbot.git
cd cbc-editorial-chatbot

2. Create and Activate Virtual Environment

python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Add Hugging Face Token
Create a .env file in the root directory with your Hugging Face token:

HUGGINGFACEHUB_API_TOKEN=your_token_here

5. Scrape Policy Documents (Optional)
To fetch CBC policy documents from the website using Selenium:

python script/scrape_cbc_policy.py

The scraped data is saved in data/raw/.

6. Build Vector Store
Generate embeddings and create the FAISS index:

python script/build_vectorstore.py
The output is saved in vector_store/.

7. Run the Chatbot

Terminal Mode:
python main.py

Gradio Web UI:
python ui/gradio.py


🧠 Technical Choices
✳️ Embedding Model
sentence-transformers/all-MiniLM-L6-v2
🔹 Fast and efficient for semantic similarity. Suitable for local deployment and question answering.

🤖 Language Model
mistralai/Mixtral-8x7B-Instruct-v0.1 via Hugging Face
🔹 Powerful instruction-tuned model used for generating accurate answers, summaries, and headlines.

🧩 Chunking Strategy
Chunk size: 500 characters

Overlap: 100 characters

Why: Based on an analysis of sentence lengths (see retriever/analyze_sentence_lengths.py):

Sentence Statistics:
- Total sentences: 4519
- Min: 1 char
- Max: 1036 chars
- Avg: 131 chars
- Median: 114 chars
- 95th percentile: 291 chars


📦 Vector Store
FAISS (Facebook AI Similarity Search)

Fast, memory-efficient local vector index.

Built via script/build_vectorstore.py.


🏁 Model Alternatives and Justification
🐑 Meta’s LLaMA Series (LLaMA 2 & LLaMA 3)
Meta’s LLaMA models — including LLaMA 2 (7B, 13B) and the more recent LLaMA 3 (8B, 70B) — are among the best open-access instruction-tuned models available today.

Why they’re great: They produce high-quality answers, handle complex reasoning well, and have strong community support and tooling.

Why we didn’t use them: While powerful, they’re a bit heavier than Mixtral and can be slower to run locally. In our testing for editorial tasks like summarization and Q&A, Mixtral gave more precise and compact results.

⚡ Mistral Models (Mistral 7B & Mixtral 8x7B)
The Mistral family brings impressive performance in a lighter footprint:

Mistral 7B is compact and fast — great for low-latency use cases.

Mixtral 8x7B uses a Mixture of Experts (MoE) setup, activating just 2 of 8 internal models at a time — giving you the performance of a large model at a lower computational cost.

Why we used Mixtral: It gave the best balance of accuracy, speed, and relevance for our editorial chatbot. Especially in summarization and multi-turn conversations, it performed consistently well.

🤖 OpenAI (GPT-4 / GPT-3.5) and Claude 3 (Anthropic)
These are the gold standards when it comes to commercial LLMs.

Why they’re amazing: They excel at deep reasoning, nuanced summaries, and generating natural-sounding language. GPT-4 in particular is still unmatched in many benchmarks.

Why we didn’t use them: They’re closed-source and require paid API access. Since our project focused on local deployment or open-access Hugging Face models, we opted for Mixtral. But if budget and privacy aren’t concerns, GPT-4 or Claude 3 are excellent choices for production-level solutions.


✅ Features Implemented
✅ Handles ambiguous or unclear queries gracefully.

✅ Tracks short-term memory/context across interactions.

✅ Gradio UI with structured input/output.

✅ Displays source document names (e.g., policy file or article ID).


🧪 Sample Test Conversations
1. 📘 Policy Q&A
User: What’s CBC’s guideline on citing anonymous sources?
Bot:

CBC's guidelines on anonymous sources are not explicitly detailed in the provided context. However, anonymous sources must be known to journalists and editors. Use is justified only if the information is essential and cannot be obtained otherwise.

Sources:

policy_21_Sources.txt

policy_23_User_Generated_Content.txt

2. 📰 Headline Suggestion
User: Suggest an SEO-optimized headline for this article:
A garbage truck fire caused long traffic lineups in St. Boniface and down Main Street...
Bot:

"Garbage Truck Fire in St. Boniface Causes Long Traffic Delays: Here's What We Know"

Sources:

News Id: 1.5456718

News Id: 1.5408046

3. 🐦 Tweet-Style Summary
User: Summarize this article for a Twitter post:
A garbage truck fire caused long traffic lineups in St. Boniface...
Bot:

🚚 A garbage truck fire in St. Boniface & Main St, Winnipeg caused long traffic delays on Friday. Firefighters extinguished the fire, and all lanes reopened by 6 p.m. CT. Cause remains unknown. #WinnipegTraffic #CBCNews

📁 Project Structure
graphql
Copy
Edit
📦 CBC Editorial Chatbot
├── main.py                      # CLI chatbot entry point
├── .env                         # Hugging Face token
├── requirements.txt
├── ui/
│   └── gradio.py                # Gradio web interface
├── script/
│   ├── scrape_cbc_policy.py     # Scraper for CBC policy documents
│   └── build_vectorstore.py     # Embedder + FAISS builder
├── retriever/
│   ├── loader.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── vector_store.py
│   └── analyze_sentence_lengths.py  # Sentence length histogram
├── chatbot/
│   ├── core.py
│   ├── llm_client.py
│   └── prompt_template.py
├── vector_store/               # Saved FAISS index
├── data/
│   ├── raw/                     # Scraped policy docs and articles
│   └── processed/               # Intermediate files or cleaned data
└── README.md


🙋‍♀️ Author
Salvia Shadbakht

AI Engineer Candidate – CBC Take-Home Assignment

🔒 License
This repository is for evaluation purposes only. Redistribution is not permitted.