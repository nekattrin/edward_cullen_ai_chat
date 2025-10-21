import gradio as gr

def chat(user_in, hist):

    return "", [{"role": "user", "content": "hello"},
                     {"role": "assistant", "content": "Hi bich"}]

def clear_chat():
    return "", []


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
    chatbot = gr.Chatbot(type='messages',
                         avatar_images=[None, 'edward.jpg'],
                         show_label=False)
    msg = gr.Textbox(show_label=False,
                     placeholder='Start conversation with Edward...')
    msg.submit(chat, [msg, chatbot], [msg, chatbot])
    clear = gr.Button("Clear chat", variant="Secondary")
    clear.click(clear_chat, outputs=[msg, chatbot])

page.launch()