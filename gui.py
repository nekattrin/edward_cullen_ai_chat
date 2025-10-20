import gradio as gr

page = gr.Blocks(
    title="Chat with Edward Cullen",
    theme=gr.themes.Soft()
)

with page:
    gr.Markdown(
        """
        # Chat with Edward Cullen
        Welcome to your personal conversation with Edward Cullen
        """
    )
    chatbot = gr.Chatbot(type='messages')
    msg = gr.Textbox()
    clear = gr.Button("Clear chat")

page.launch()