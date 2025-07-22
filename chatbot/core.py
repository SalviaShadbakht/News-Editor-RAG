from .llm_client import client
from .prompt_template import SYSTEM_PROMPT
from retriever.embedder import get_hf_embedder
from retriever.vector_store import get_retriever, retrieve_by_threshold

def run_chatbot():
    # Load embedder and retriever
    embedder = get_hf_embedder()

    # Initialize chat history with system prompt
    chat_history = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("CBC Assistant is ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Retrieve context from FAISS using LangChain new method
        docs=retrieve_by_threshold(user_input, embedder)

        # Prepare context for the LLM
        context_blocks = []
        sources = set()
        for doc in docs:
            source = doc.metadata.get("source", "Unknown Source")
            sources.add(source)
            context_blocks.append(f"[Source: {source}]\n{doc.page_content}")
        context = "\n\n".join(context_blocks)


        # Combine context with question
        full_user_prompt = f"Context:\n{context}\n\nQuestion:\n{user_input}"

        # Add user message to history
        chat_history.append({"role": "user", "content": full_user_prompt})

        # Generate response
        try:
            completion = client.chat.completions.create(
                model="mistralai/Mixtral-8x7B-Instruct-v0.1",
                messages=chat_history,
                max_tokens=512,
                temperature=0.7,
            )
            assistant_reply = completion.choices[0].message.content
        except Exception as e:
            assistant_reply = f"⚠️ Error: {e}"

        # Add assistant response to history
        chat_history.append({"role": "assistant", "content": assistant_reply})

        # Show response
        print(f"\nAssistant: {assistant_reply}\n")
        if sources:
            print("📚 Sources:")
            for src in sources:
                print(f"- {src}")


def get_response_forUI(user_input, model_history, display_history):
    """
    user_input: str, the current user message
    chat_history: list of (user_msg, bot_reply) tuples

    returns: (assistant_reply, updated_chat_history)
    """

    embedder = get_hf_embedder()
    # retriever = get_retriever(embedder, "vector_store/faiss_index")

    # Build chat messages for the LLM
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, bot_msg in model_history:
        messages.append({"role": "user", "content": user_msg})
        messages.append({"role": "assistant", "content": bot_msg})

    # Add context from retriever
    # docs = retriever.invoke(user_input)
    docs=retrieve_by_threshold(user_input, embedder)
    context = []
    sources = set()

    for doc in docs:
        source = doc.metadata.get("source", "Unknown Source")
        sources.add(source)
        context.append(f"{doc.page_content}")

    full_user_prompt = f"Context:\n{context}\n\nQuestion:\n{user_input}"
    messages.append({"role": "user", "content": full_user_prompt})

    completion = client.chat.completions.create(
        model="mistralai/Mixtral-8x7B-Instruct-v0.1",
        messages=messages,
        max_tokens=512,
        temperature=0.7,
    )

    assistant_reply = completion.choices[0].message.content
    sources_text = "\n\n---\n**Sources:**\n" + "\n".join(f"- {s}" for s in sources) if sources else ""

    full_reply_for_display = assistant_reply + sources_text

    # Append new turns
    model_history.append({"role": "user", "content": user_input})
    model_history.append({"role": "assistant", "content": assistant_reply})  # No sources

    display_history.append((user_input, full_reply_for_display))  # With sources

    return display_history, model_history