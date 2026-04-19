# 🌌 AetherPlay — AI Multi-Tool Playground

> An elegant, all-in-one AI playground built with Gradio featuring multiple AI-powered tools in a single beautiful dark-themed interface — summarize text, analyze sentiment, generate code, translate, enhance writing, and chat with AI.

[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)](https://python.org)
[![Gradio](https://img.shields.io/badge/Gradio-4.44+-ff7c00?logo=gradio&logoColor=white)](https://gradio.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-e94560.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production_Ready-3fb950)]()

---

## 🖥 About

**AetherPlay** is a multi-tool AI playground that brings together six powerful AI capabilities under one beautiful, custom-themed Gradio interface. Each tool is designed for a specific task and can work independently or as part of a larger workflow.

Built with a premium dark theme inspired by modern developer tools, AetherPlay demonstrates how to create production-quality AI interfaces with Python and Gradio.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 📝 **Text Summarizer** | Extractive summarization with TF scoring and compression stats |
| 🎭 **Sentiment Analyzer** | Lexicon-based analysis with negation handling and intensity detection |
| 💻 **Code Generator** | Template-based generation for Python, JS, TS, Rust, Go, SQL, Bash |
| 🌐 **Text Translator** | Multi-language translation with auto-detection (demo mode) |
| ✍ **Text Enhancer** | Style-based writing improvement (Professional, Casual, Academic, Creative, Concise) |
| 💬 **AI Chatbot** | Conversational agent with personality, keyword matching, and tool guidance |
| 🎨 **Custom Dark Theme** | Premium dark UI with accent colors, custom typography, and polished layout |
| 🔌 **Modular Architecture** | Each tool is a standalone module, easy to extend or replace |

---

## 📸 Screenshots

> *Launch the app to explore the beautiful dark interface with all 6 AI tools!*

| Summarizer | Sentiment | Code Gen | Translator | Enhancer | Chat |
|:----------:|:---------:|:--------:|:----------:|:--------:|:----:|
| 📝 | 🎭 | 💻 | 🌐 | ✍ | 💬 |

---

## 🛠 Tech Stack

| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.11+ | Core language |
| Gradio | 4.44+ | Web UI framework |
| NLTK | 3.8+ | Text processing |
| Pillow | 10.2+ | Image handling |

---

## 📂 Project Structure

```
AetherPlay/
├── run.py                              # Application entry point
├── requirements.txt                    # Dependencies
├── LICENSE                             # MIT License
├── README.md
├── .gitignore
└── aetherplay/
    ├── __init__.py                     # Package metadata
    ├── app.py                          # Gradio app + custom theme
    ├── tools/
    │   ├── __init__.py
    │   ├── text_summarizer.py          # Extractive summarization
    │   ├── sentiment_analyzer.py       # Lexicon sentiment analysis
    │   ├── code_generator.py           # Multi-language code gen
    │   ├── text_translator.py          # Translation module
    │   ├── text_enhancer.py            # Writing style enhancer
    │   └── chatbot.py                  # Conversational AI agent
    └── utils/
        └── __init__.py
```

---

## 🚀 Installation

```bash
git clone https://github.com/facingshootingstar/AetherPlay.git
cd AetherPlay

python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

---

## ▶ How to Run

```bash
python run.py
```

Open your browser at `http://localhost:7860` to explore all AI tools.

---

## 📝 Tool Guide

### Text Summarizer
Paste any long text → adjust summary length → click Summarize. Uses extractive TF-based scoring.

### Sentiment Analyzer
Enter text → get positive/negative/neutral breakdown with confidence scores and detected words.

### Code Generator
Describe what you need → select language → get clean, commented code with proper structure.

### Translator
Enter text → select source/target languages → translate (demo mode with common phrase dictionary).

### Text Enhancer
Paste your writing → choose style → get enhanced version with tracked changes list.

### AI Chatbot
Type messages → chat with AetherBot about tools, jokes, or general topics.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<p align="center">
  <b>Built with 🌌 by <a href="https://github.com/facingshootingstar">facingshootingstar</a></b><br>
  <i>If you find this useful, give it a ⭐!</i>
</p>
