import gradio as gr
from llm_chat import chat

custom_css = """
footer {visibility: hidden;}
#header {text-align:center}
"""

with gr.Blocks(title="Harsh Career AI Agent", css=custom_css, theme=gr.themes.Soft()) as demo:

    gr.Markdown(
    """
    # 🤖 Harsh Dwivedi – Career AI Agent
    Ask my AI assistant about my experience, projects, skills, or background.
    """,
    elem_id="header"
    )

    with gr.Row():

        with gr.Column(scale=1):

            gr.Markdown(
            """
            ### 👨‍💻 About Me
            Full-stack developer at **IBM** working on enterprise healthcare systems.

            Interested in:
            - Generative AI
            - Backend devlopment
            - Cloud & DevOps
            - AI Automation
            """
            )

        with gr.Column(scale=3):

            gr.Markdown("### 💬 Chat With My AI")

            gr.ChatInterface(chat)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        css=custom_css
    )