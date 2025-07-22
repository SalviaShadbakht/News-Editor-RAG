import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import gradio as gr
from chatbot.core import get_response_forUI

def chatbot_interface(user_input, state):
    model_history, display_history = state  # Unpack
    display_history, model_history = get_response_forUI(user_input, model_history, display_history)
    return display_history, [model_history, display_history], ""  # Re-pack

with gr.Blocks(title="CBC Chatbot") as demo:
    gr.Markdown("<h1 style='text-align: center;'>📚 CBC Editorial Assistant Chatbot</h1>")

    chatbot = gr.Chatbot(label="Chat History", height=750)
    msg = gr.Textbox(placeholder="Ask your question here...", show_label=False)

    state = gr.State([[], []])  # [model_history, display_history]

    msg.submit(chatbot_interface, [msg, state],  outputs=[chatbot, state, msg])#[chatbot, state])

demo.launch(share=True,inbrowser=True)



