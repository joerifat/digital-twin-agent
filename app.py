from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from style import CSS, JS, HEADER, FOOTER, EXAMPLES
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = "llama3.2:3b"
OLLAMA_BASE_URL= "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    messages = system + history + [{"role": "user", "content": message}]
    response = ollama.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = ollama.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


if __name__ == "__main__":

    theme = gr.themes.Base(
        primary_hue="sky",
        secondary_hue="indigo",
        neutral_hue="slate",
        font=["Inter", "sans-serif"]
    )

    with gr.Blocks(
        title="Youssef Rifat | AI Digital Twin"
    ) as demo:

        gr.HTML(HEADER)

        chatbot = gr.Chatbot(
            elem_id="digital-twin-chat",
            height=480,
            show_label=False,
            placeholder="""
                <h2>Welcome to my Digital Twin</h2>
                <p>Ask me anything about my career,
                technical skills, or AI projects.</p>
            """
        )

        textbox = gr.Textbox(
            placeholder="Ask me anything...",
            show_label=False,
            container=False,
            scale=8
        )

        gr.ChatInterface(
            fn=chat,
            chatbot=chatbot,
            textbox=textbox,
            examples=EXAMPLES,
            cache_examples=False
        )

        gr.HTML(FOOTER)

    demo.launch(
        css=CSS,
        js=JS,
        theme=theme
    )