
import gradio as gr
def chat(message, history, instruction):
    history = history or []
    if not message.strip():
        return history, "Please enter a message."
    reply = "Demo response: You entered - " + message
    if instruction.strip():
        reply += "\nCustom instruction: " + instruction
    tokens = len(message.split())
    cost = tokens * 0.00001
    reply += f"\nApproximate tokens: {tokens}"
    reply += f"\nDemo estimated cost: ${cost:.5f}"
    history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": reply}
    ]
    return history, ""
def clear_chat():
    return [], ""
with gr.Blocks() as demo:
    gr.Markdown("# AI Chat Application")
    instruction = gr.Textbox(label="Custom Instructions")
    chatbot = gr.Chatbot()
    message = gr.Textbox(placeholder="Enter your message...")
    with gr.Row():
        send = gr.Button("Send")
        clear = gr.Button("Clear Chat")
    send.click(
        chat,
        [message, chatbot, instruction],
        [chatbot, message]
    )
    message.submit(
        chat,
        [message, chatbot, instruction],
        [chatbot, message]
    )
    clear.click(clear_chat, outputs=[chatbot, message])
demo.launch()
