"""Sentiment Analyzer – rule-based sentiment detection with emoji visualization."""

import re
from collections import defaultdict

# Lexicon-based sentiment words
POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "wonderful", "fantastic", "love",
    "happy", "joy", "beautiful", "perfect", "brilliant", "awesome", "superb",
    "outstanding", "delightful", "pleasant", "magnificent", "incredible",
    "remarkable", "impressive", "enjoy", "best", "favorite", "recommend",
    "thank", "thanks", "grateful", "appreciate", "pleased", "glad",
    "exciting", "inspired", "positive", "success", "win", "achieve",
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "horrible", "hate", "worst", "poor",
    "ugly", "sad", "angry", "boring", "disappointing", "fail", "failure",
    "wrong", "broken", "useless", "waste", "stupid", "annoying", "frustrated",
    "disgusting", "pathetic", "dreadful", "miserable", "negative", "problem",
    "issue", "bug", "error", "crash", "slow", "expensive", "difficult",
}

INTENSIFIERS = {"very", "extremely", "really", "absolutely", "incredibly", "super", "totally"}
NEGATORS = {"not", "no", "never", "neither", "nobody", "nothing", "hardly", "barely", "don't", "doesn't", "didn't", "won't", "can't", "couldn't", "shouldn't"}


def analyze_sentiment(text: str) -> tuple[dict, dict]:
    """Analyze sentiment of text and return label scores + detailed analysis."""
    if not text or not text.strip():
        return {"😐 Neutral": 1.0}, {"error": "Please enter text to analyze."}

    words = re.findall(r"\b[a-z']+\b", text.lower())
    pos_count, neg_count = 0, 0
    pos_found, neg_found = [], []
    intensity = 1.0

    for i, word in enumerate(words):
        # Check for intensifiers
        if word in INTENSIFIERS:
            intensity = 1.5
            continue

        # Check for negation
        negated = any(words[j] in NEGATORS for j in range(max(0, i - 2), i))

        if word in POSITIVE_WORDS:
            if negated:
                neg_count += intensity
                neg_found.append(f"not {word}")
            else:
                pos_count += intensity
                pos_found.append(word)
        elif word in NEGATIVE_WORDS:
            if negated:
                pos_count += intensity
                pos_found.append(f"not {word}")
            else:
                neg_count += intensity
                neg_found.append(word)

        intensity = 1.0  # Reset after use

    total = pos_count + neg_count
    if total == 0:
        scores = {"😐 Neutral": 0.85, "😊 Positive": 0.10, "😠 Negative": 0.05}
        sentiment = "Neutral"
        confidence = 0.85
    else:
        pos_ratio = pos_count / total
        neg_ratio = neg_count / total

        if pos_ratio > 0.6:
            sentiment = "Positive"
            confidence = pos_ratio
            scores = {"😊 Positive": pos_ratio, "😐 Neutral": 0.05, "😠 Negative": neg_ratio - 0.05 if neg_ratio > 0.05 else 0}
        elif neg_ratio > 0.6:
            sentiment = "Negative"
            confidence = neg_ratio
            scores = {"😠 Negative": neg_ratio, "😐 Neutral": 0.05, "😊 Positive": pos_ratio - 0.05 if pos_ratio > 0.05 else 0}
        else:
            sentiment = "Mixed"
            confidence = 0.5
            scores = {"🤔 Mixed": 0.5, "😊 Positive": pos_ratio * 0.5, "😠 Negative": neg_ratio * 0.5}

    detail = {
        "overall_sentiment": sentiment,
        "confidence": f"{confidence:.1%}",
        "positive_words_found": pos_found[:10],
        "negative_words_found": neg_found[:10],
        "positive_score": round(pos_count, 2),
        "negative_score": round(neg_count, 2),
        "word_count": len(words),
    }

    return scores, detail
