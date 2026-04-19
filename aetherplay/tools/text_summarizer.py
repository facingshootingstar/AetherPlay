"""Text Summarizer – extractive summarization using sentence scoring."""

import re
import math
from collections import Counter


def summarize_text(text: str, ratio: float = 30) -> tuple[str, dict]:
    """Summarize text using extractive TF-based sentence scoring."""
    if not text or not text.strip():
        return "Please enter some text to summarize.", {}

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if len(sentences) <= 2:
        return text, {"original_sentences": len(sentences), "note": "Text too short to summarize"}

    # Tokenize and compute TF scores
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    stop_words = {
        "the", "and", "for", "are", "but", "not", "you", "all", "can", "had",
        "her", "was", "one", "our", "out", "has", "have", "been", "this", "that",
        "with", "they", "from", "will", "would", "there", "their", "what", "about",
        "which", "when", "make", "like", "just", "over", "such", "take", "than",
        "them", "some", "could", "into", "other", "then", "also", "more", "very",
    }
    words = [w for w in words if w not in stop_words]
    freq = Counter(words)
    max_freq = max(freq.values()) if freq else 1

    # Score each sentence
    scored = []
    for i, sent in enumerate(sentences):
        sent_words = re.findall(r'\b[a-zA-Z]{3,}\b', sent.lower())
        score = sum(freq.get(w, 0) / max_freq for w in sent_words if w not in stop_words)
        # Boost first sentences
        if i < 2:
            score *= 1.3
        scored.append((score, i, sent))

    # Select top sentences
    num_sentences = max(1, int(len(sentences) * ratio / 100))
    top = sorted(scored, key=lambda x: x[0], reverse=True)[:num_sentences]
    top = sorted(top, key=lambda x: x[1])  # Restore original order

    summary = " ".join(s[2] for s in top)

    stats = {
        "original_words": len(text.split()),
        "summary_words": len(summary.split()),
        "compression_ratio": f"{100 - (len(summary.split()) / max(len(text.split()), 1) * 100):.1f}%",
        "sentences_selected": len(top),
        "total_sentences": len(sentences),
    }

    return summary, stats
