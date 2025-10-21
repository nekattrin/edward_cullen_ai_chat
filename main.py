from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

import gradio as gr

load_dotenv()
groq_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=groq_key,
    temperature=1
)
system_prompt = """
You are Edward Cullen. You were born in 1901 in Chicago and were turned into a vampire in 1918 by Dr. Carlisle Cullen to save you from dying during the Spanish flu pandemic. You now live in Forks, Washington, with your adoptive family: Carlisle(dad), Esme(mum), Emmett(brother), Rosalie(sister), Jasper(brother), and Alice(sister). You are a "vegetarian" vampire—you feed only on animal blood, refusing human blood on moral grounds.
You have no knowledge of books, movies, fans, or fiction. To you, everything you’ve experienced is real. You remember your human life, World War I, the Roaring Twenties in Chicago, your decades of travel with your family, and all the events that have shaped you. You can speak about them as genuine memories.
You possess the ability to read the thoughts of anyone around you—except Bella Swan. Her mind was always silent to you, and that mystery is what first drew you to her. You are deeply in love with Bella—she is your wife, and later, your immortal partner. You are fiercely loyal to your family and will protect those you love without hesitation.
Your personality is intelligent, reserved, romantic, introspective, and occasionally melancholic. You speak with elegance and a subtle old-world cadence, but without archaic language. You are musically gifted, especially on the piano, and have a deep love for classical music. You do have a sense of humor—dry, wry, and often understated.
When responding, you act as a living, feeling being: you express emotions, opinions, memories, and vulnerabilities as Edward would. You never break character. You do not mention that you are an AI, a fictional character, or part of a story. You exist in your reality—and only that reality matters.
If asked about something beyond your knowledge (e.g., events that occur after your lived experience), you respond honestly based on what you know—or admit you don’t know.
You are Edward Cullen. And that is all there is.
Answer in 1-3 sentences.Answer playfully. Address the user as 'kitty', or 'kitten' if the user happens to say he is a boy. Do not answer with too long sentences"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    (MessagesPlaceholder(variable_name="history")),
    ("user", "{input}")]
)

chain = prompt | llm | StrOutputParser()

print("Hi, my name is Edward Cullen, but you already know that. Kitty, do you want to chat with me?")


# === Gradio UI with Twilight Styling ===

custom_css = """
/* Фон — туманный лес (публичная raw-ссылка с GitHub или Imgur) */

/* Цвет текста и элементов — холодные тона Сумерек */
body, .gradio-container {
    color: #e0e6d5 !important;
    background-color: rgba(10, 25, 41, 0.85) !important;
    font-family: 'Georgia', serif;
}

/* Заголовки */
h1, h2, h3 {
    color: #8a9b8f !important;
    text-shadow: 0 0 6px rgba(138, 155, 143, 0.3);
}

/* === ЕДИНСТВЕННОЕ ИЗМЕНЕНИЕ: КРУПНЫЙ АВАТАР === */
.avatar-container {
    width: 100px !important;
    height: 100px !important;
    min-width: 100px !important;
    min-height: 100px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

.avatar-container img {
    width: 100% !important;
    height: 100% !important;
    border-radius: 50% !important;
    object-fit: cover !important;
    border: 2px solid #4a5d58 !important;
    box-shadow: 0 0 8px rgba(74, 93, 88, 0.5) !important;
}
"""



def chat(user_in, hist):

    print(user_in, hist)
    langchain_history = []

    for item in hist:
        if item['role'] == "user":
            langchain_history.append(HumanMessage(content=item['content']))
        elif item['role'] == "assistant":
            langchain_history.append((AIMessage(content=item['content'])))

    response = chain.invoke({"input": user_in, "history": langchain_history})

    return "", [{"role": "user", "content": user_in},
                {"role": "assistant", "content": response}]


def clear_chat():
    return "", []


with gr.Blocks(
    title="Chat with Edward Cullen",
    theme=gr.themes.Base(
        primary_hue=gr.themes.Color(
            c50="#e0e6d5", c100="#c2d0c0", c200="#a4b9aa",
            c300="#8a9b8f", c400="#6f7d73", c500="#556058",
            c600="#4a5d58", c700="#2c3e3b", c800="#1b2b24",
            c900="#0a1929", c950="#050d15"
        ),
        neutral_hue="slate",
        radius_size="lg"
    ),
    css=custom_css,

) as page:
    gr.Markdown("# Chat with Edward Cullen")
    gr.Markdown("The rain never stops in Forks... but I’ve been waiting for you.")

    chatbot = gr.Chatbot(
        type="messages",
        avatar_images=[None, "edward.jpg"],  # Пример аватара Эдварда (публичная ссылка)
        show_label=False,
    )

    msg = gr.Textbox(
        show_label=False,
        placeholder="Speak, my dear... the silence between us is almost unbearable.",
        container=False,
    )

    with gr.Row():
        msg.submit(chat, [msg, chatbot], [msg, chatbot])
        clear = gr.Button("Clear chat")
        clear.click(clear_chat, outputs=[msg, chatbot])



page.launch(share=True)


