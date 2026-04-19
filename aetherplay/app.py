"""Main Gradio application with custom dark theme and tabbed AI tools."""

import gradio as gr
from aetherplay.tools.text_summarizer import summarize_text
from aetherplay.tools.sentiment_analyzer import analyze_sentiment
from aetherplay.tools.code_generator import generate_code
from aetherplay.tools.text_translator import translate_text
from aetherplay.tools.chatbot import chat_respond
from aetherplay.tools.text_enhancer import enhance_text

# ── Custom Dark Theme ───────────────────────────────────────────────────────────
THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.Color(
        c50="#fef2f4", c100="#fde6e9", c200="#fbd0d8",
        c300="#f7a8b8", c400="#f17a93", c500="#e94560",
        c600="#d6234a", c700="#b31d3f", c800="#962038",
        c900="#7f1f36", c950="#45091a",
    ),
    secondary_hue=gr.themes.colors.Color(
        c50="#f0f4ff", c100="#dfe6ff", c200="#c5d1ff",
        c300="#a2b4ff", c400="#7b8eff", c500="#5a62fc",
        c600="#3f3bf2", c700="#312fde", c800="#2928b4",
        c900="#27278e", c950="#181753",
    ),
    neutral_hue=gr.themes.colors.Color(
        c50="#f6f8fa", c100="#eceef1", c200="#d0d7de",
        c300="#afb8c1", c400="#8b949e", c500="#6e7781",
        c600="#57606a", c700="#424a53", c800="#30363d",
        c900="#21262d", c950="#0d1117",
    ),
    font=["Inter", "Segoe UI", "sans-serif"],
    font_mono=["JetBrains Mono", "Fira Code", "monospace"],
).set(
    body_background_fill="#0d1117",
    body_background_fill_dark="#0d1117",
    block_background_fill="#161b22",
    block_background_fill_dark="#161b22",
    block_border_width="1px",
    block_border_color="#21262d",
    block_border_color_dark="#21262d",
    block_radius="14px",
    input_background_fill="#0d1117",
    input_background_fill_dark="#0d1117",
    input_border_color="#30363d",
    input_border_color_dark="#30363d",
    input_border_color_focus="#e94560",
    input_border_color_focus_dark="#e94560",
    button_primary_background_fill="#e94560",
    button_primary_background_fill_dark="#e94560",
    button_primary_background_fill_hover="#ff5a75",
    button_primary_background_fill_hover_dark="#ff5a75",
    button_primary_text_color="white",
    button_secondary_background_fill="#21262d",
    button_secondary_background_fill_dark="#21262d",
    button_secondary_text_color="#c9d1d9",
    body_text_color="#c9d1d9",
    body_text_color_dark="#c9d1d9",
    block_title_text_color="#f0f6fc",
    block_title_text_color_dark="#f0f6fc",
    block_label_text_color="#8b949e",
    block_label_text_color_dark="#8b949e",
)

CSS = """
.gradio-container { max-width: 1200px !important; }
footer { display: none !important; }
.tab-nav button { font-size: 15px !important; padding: 12px 24px !important; }
.tab-nav button.selected {
    border-bottom: 3px solid #e94560 !important;
    color: #e94560 !important;
    font-weight: 600 !important;
}
h1 { color: #f0f6fc !important; }
h2, h3 { color: #e0e0e0 !important; }
.prose p { color: #8b949e !important; }
"""


def create_app() -> gr.Blocks:
    """Build and return the Gradio Blocks application."""

    with gr.Blocks(theme=THEME, css=CSS, title="AetherPlay – AI Playground") as app:

        # ── Header ──────────────────────────────────────────────────────
        gr.Markdown("""
        # 🌌 AetherPlay — AI Multi-Tool Playground
        > *Explore multiple AI capabilities in one elegant interface. Summarize, analyze, generate, translate, and chat — all powered by cutting-edge models.*
        """)

        with gr.Tabs():

            # ── Tab 1: Text Summarizer ──────────────────────────────────
            with gr.Tab("📝 Summarizer"):
                gr.Markdown("### ✨ AI Text Summarizer\nPaste any text and get a concise summary.")
                with gr.Row():
                    with gr.Column():
                        sum_input = gr.Textbox(
                            label="Input Text", lines=10,
                            placeholder="Paste your article, document, or long text here..."
                        )
                        sum_ratio = gr.Slider(10, 80, value=30, step=5, label="Summary Length (%)")
                        sum_btn = gr.Button("🔮 Summarize", variant="primary")
                    with gr.Column():
                        sum_output = gr.Textbox(label="Summary", lines=10, interactive=False)
                        sum_stats = gr.JSON(label="Statistics")
                sum_btn.click(summarize_text, inputs=[sum_input, sum_ratio], outputs=[sum_output, sum_stats])

            # ── Tab 2: Sentiment Analyzer ───────────────────────────────
            with gr.Tab("🎭 Sentiment"):
                gr.Markdown("### 🎭 Sentiment Analyzer\nAnalyze the emotional tone of any text.")
                with gr.Row():
                    with gr.Column():
                        sent_input = gr.Textbox(
                            label="Text to Analyze", lines=6,
                            placeholder="Enter text to analyze sentiment..."
                        )
                        sent_btn = gr.Button("🔍 Analyze Sentiment", variant="primary")
                    with gr.Column():
                        sent_label = gr.Label(label="Sentiment Result")
                        sent_detail = gr.JSON(label="Detailed Analysis")
                sent_btn.click(analyze_sentiment, inputs=[sent_input], outputs=[sent_label, sent_detail])

            # ── Tab 3: Code Generator ───────────────────────────────────
            with gr.Tab("💻 Code Gen"):
                gr.Markdown("### 💻 Code Generator\nDescribe what you need and get clean code.")
                with gr.Row():
                    with gr.Column():
                        code_prompt = gr.Textbox(
                            label="Description", lines=4,
                            placeholder="Describe the function or code you need..."
                        )
                        code_lang = gr.Dropdown(
                            ["Python", "JavaScript", "TypeScript", "Rust", "Go", "SQL", "Bash"],
                            value="Python", label="Language"
                        )
                        code_btn = gr.Button("⚡ Generate Code", variant="primary")
                    with gr.Column():
                        code_output = gr.Code(label="Generated Code", language="python", lines=20)
                code_btn.click(generate_code, inputs=[code_prompt, code_lang], outputs=[code_output])

            # ── Tab 4: Translator ───────────────────────────────────────
            with gr.Tab("🌐 Translator"):
                gr.Markdown("### 🌐 Text Translator\nTranslate text between languages.")
                with gr.Row():
                    with gr.Column():
                        trans_input = gr.Textbox(label="Source Text", lines=6, placeholder="Enter text...")
                        with gr.Row():
                            trans_from = gr.Dropdown(
                                ["Auto-Detect", "English", "Vietnamese", "French", "Spanish",
                                 "German", "Japanese", "Korean", "Chinese"],
                                value="Auto-Detect", label="From"
                            )
                            trans_to = gr.Dropdown(
                                ["English", "Vietnamese", "French", "Spanish",
                                 "German", "Japanese", "Korean", "Chinese"],
                                value="Vietnamese", label="To"
                            )
                        trans_btn = gr.Button("🔄 Translate", variant="primary")
                    with gr.Column():
                        trans_output = gr.Textbox(label="Translation", lines=6, interactive=False)
                        trans_info = gr.JSON(label="Translation Info")
                trans_btn.click(translate_text, inputs=[trans_input, trans_from, trans_to],
                                outputs=[trans_output, trans_info])

            # ── Tab 5: Text Enhancer ────────────────────────────────────
            with gr.Tab("✍ Enhancer"):
                gr.Markdown("### ✍ Text Enhancer\nImprove your writing with AI suggestions.")
                with gr.Row():
                    with gr.Column():
                        enh_input = gr.Textbox(label="Original Text", lines=8, placeholder="Paste text to enhance...")
                        enh_style = gr.Dropdown(
                            ["Professional", "Casual", "Academic", "Creative", "Concise"],
                            value="Professional", label="Writing Style"
                        )
                        enh_btn = gr.Button("✨ Enhance", variant="primary")
                    with gr.Column():
                        enh_output = gr.Textbox(label="Enhanced Text", lines=8, interactive=False)
                        enh_changes = gr.JSON(label="Enhancements Applied")
                enh_btn.click(enhance_text, inputs=[enh_input, enh_style], outputs=[enh_output, enh_changes])

            # ── Tab 6: AI Chatbot ───────────────────────────────────────
            with gr.Tab("💬 Chat"):
                gr.Markdown("### 💬 AI Chatbot\nHave a conversation with AI.")
                chatbot = gr.Chatbot(label="Conversation", height=450, type="messages")
                with gr.Row():
                    chat_input = gr.Textbox(
                        label="Message", placeholder="Type your message...",
                        scale=4, show_label=False
                    )
                    chat_btn = gr.Button("Send 🚀", variant="primary", scale=1)
                clear_btn = gr.Button("🗑 Clear Chat", variant="secondary")

                def respond(message, history):
                    reply = chat_respond(message, history)
                    history.append({"role": "user", "content": message})
                    history.append({"role": "assistant", "content": reply})
                    return "", history

                chat_btn.click(respond, inputs=[chat_input, chatbot], outputs=[chat_input, chatbot])
                chat_input.submit(respond, inputs=[chat_input, chatbot], outputs=[chat_input, chatbot])
                clear_btn.click(lambda: ([], ""), outputs=[chatbot, chat_input])

        # ── Footer ──────────────────────────────────────────────────────
        gr.Markdown("""
        ---
        <center>
        <b>🌌 AetherPlay v1.0.0</b> · Built by <a href="https://github.com/facingshootingstar" style="color:#e94560">facingshootingstar</a>
        · All processing runs locally
        </center>
        """)

    return app
