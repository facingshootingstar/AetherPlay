"""AI Chatbot – rule-based conversational agent with personality."""

import random
from datetime import datetime

RESPONSES = {
    "greeting": [
        "Hey there! 🌟 I'm AetherBot. How can I help you today?",
        "Hello! 👋 Welcome to AetherPlay. What would you like to explore?",
        "Hi! 🚀 Great to see you. Ask me anything!",
    ],
    "farewell": [
        "Goodbye! 👋 Come back anytime you need AI assistance!",
        "See you later! 🌙 It was fun chatting.",
        "Bye! ✨ Have a wonderful day!",
    ],
    "thanks": [
        "You're welcome! 😊 Happy to help.",
        "Anytime! 🌟 That's what I'm here for.",
        "No problem at all! Let me know if you need anything else.",
    ],
    "help": [
        "Sure! Here's what I can help with:\n\n"
        "📝 **Summarizer** — Condense long texts\n"
        "🎭 **Sentiment** — Analyze emotions in text\n"
        "💻 **Code Gen** — Generate code snippets\n"
        "🌐 **Translator** — Translate between languages\n"
        "✍ **Enhancer** — Improve your writing\n\n"
        "Just switch to any tab to try them!",
    ],
    "about": [
        "I'm **AetherBot**, part of the AetherPlay AI playground! 🌌\n\n"
        "I'm built to demonstrate conversational AI capabilities. "
        "While I use pattern matching (not a large language model), "
        "I can still help you navigate the tools and have a fun chat! 🤖",
    ],
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😄",
        "There are only 10 types of people: those who understand binary and those who don't. 🔢",
        "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?' 🍺",
        "Why was the JavaScript developer sad? Because he didn't Node how to Express himself. 😢",
    ],
    "capabilities": [
        "I can do several things:\n\n"
        "💬 Chat with you (that's what we're doing!)\n"
        "🧠 Answer questions about AI and tech\n"
        "😄 Tell jokes\n"
        "📖 Explain AetherPlay's tools\n"
        "⏰ Tell you the time\n\n"
        "Try asking me something specific!",
    ],
    "time": [
        f"It's currently **{datetime.now().strftime('%I:%M %p')}** on {datetime.now().strftime('%B %d, %Y')} ⏰",
    ],
    "default": [
        "That's an interesting thought! 🤔 Could you tell me more?",
        "Hmm, I'm not sure about that. But I'm always learning! 📚",
        "Great question! While I might not have the perfect answer, "
        "try using one of the AI tools in the other tabs for more complex tasks.",
        "I appreciate the question! As a demo chatbot, my knowledge is limited, "
        "but feel free to explore the other tools. 🌟",
    ],
}

KEYWORDS = {
    "greeting": ["hello", "hi", "hey", "greetings", "sup", "howdy", "morning", "evening", "afternoon"],
    "farewell": ["bye", "goodbye", "see you", "farewell", "later", "exit", "quit"],
    "thanks": ["thank", "thanks", "thx", "appreciate", "grateful"],
    "help": ["help", "what can you", "how do i", "guide", "tutorial"],
    "about": ["who are you", "what are you", "about you", "your name", "introduce"],
    "joke": ["joke", "funny", "laugh", "humor", "make me laugh"],
    "capabilities": ["can you do", "features", "capabilities", "what do you do"],
    "time": ["time", "what time", "date", "today"],
}


def chat_respond(message: str, history: list) -> str:
    """Generate a response based on the user message."""
    if not message or not message.strip():
        return "I didn't catch that. Could you say something? 😊"

    msg_lower = message.lower().strip()

    # Match keywords to response categories
    for category, keywords in KEYWORDS.items():
        if any(kw in msg_lower for kw in keywords):
            return random.choice(RESPONSES[category])

    return random.choice(RESPONSES["default"])
