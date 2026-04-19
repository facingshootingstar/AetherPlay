"""Text Enhancer – improve writing quality with style adjustments."""

import re


STYLE_RULES = {
    "Professional": {
        "replacements": {
            r"\bkinda\b": "somewhat", r"\bgonna\b": "going to",
            r"\bwanna\b": "want to", r"\bgotta\b": "have to",
            r"\byeah\b": "yes", r"\bnope\b": "no",
            r"\bstuff\b": "materials", r"\bthing\b": "aspect",
            r"\bthings\b": "aspects", r"\bcool\b": "excellent",
            r"\bawesome\b": "outstanding", r"\bbig\b": "significant",
            r"\bbad\b": "suboptimal", r"\bgood\b": "favorable",
            r"\bget\b": "obtain", r"\bfix\b": "resolve",
        },
        "prefix": "",
        "suffix": "",
    },
    "Casual": {
        "replacements": {
            r"\bmoreover\b": "also", r"\bfurthermore\b": "plus",
            r"\bnevertheless\b": "but still", r"\bconsequently\b": "so",
            r"\butilize\b": "use", r"\bcommence\b": "start",
            r"\bterminate\b": "end", r"\bpurchase\b": "buy",
        },
        "prefix": "",
        "suffix": "",
    },
    "Academic": {
        "replacements": {
            r"\bshow\b": "demonstrate", r"\buse\b": "utilize",
            r"\bstart\b": "commence", r"\bend\b": "conclude",
            r"\bhelp\b": "facilitate", r"\bmake\b": "construct",
            r"\blook at\b": "examine", r"\bfind out\b": "ascertain",
            r"\bbig\b": "substantial", r"\bsmall\b": "minimal",
        },
        "prefix": "",
        "suffix": "",
    },
    "Creative": {
        "replacements": {
            r"\bsaid\b": "whispered", r"\bwalked\b": "wandered",
            r"\bran\b": "dashed", r"\blooked\b": "gazed",
            r"\bbig\b": "magnificent", r"\bsmall\b": "tiny",
            r"\bdark\b": "shadowy", r"\bbright\b": "luminous",
        },
        "prefix": "",
        "suffix": "",
    },
    "Concise": {
        "replacements": {
            r"\bin order to\b": "to", r"\bdue to the fact that\b": "because",
            r"\bat this point in time\b": "now", r"\bin the event that\b": "if",
            r"\bfor the purpose of\b": "to", r"\bwith regard to\b": "about",
            r"\bin spite of\b": "despite", r"\bon account of\b": "because",
            r"\bit is important to note that\b": "",
            r"\bit should be noted that\b": "",
        },
        "prefix": "",
        "suffix": "",
    },
}


def enhance_text(text: str, style: str = "Professional") -> tuple[str, dict]:
    """Enhance text based on selected writing style."""
    if not text or not text.strip():
        return "Please enter text to enhance.", {}

    rules = STYLE_RULES.get(style, STYLE_RULES["Professional"])
    enhanced = text
    changes = []

    for pattern, replacement in rules["replacements"].items():
        matches = re.findall(pattern, enhanced, flags=re.IGNORECASE)
        if matches:
            enhanced = re.sub(pattern, replacement, enhanced, flags=re.IGNORECASE)
            for m in matches:
                changes.append(f"'{m}' → '{replacement}'")

    # Capitalize first letter of sentences
    enhanced = re.sub(r'(?<=\. )([a-z])', lambda m: m.group(1).upper(), enhanced)
    if enhanced and enhanced[0].islower():
        enhanced = enhanced[0].upper() + enhanced[1:]

    # Remove double spaces
    enhanced = re.sub(r' {2,}', ' ', enhanced)

    info = {
        "style_applied": style,
        "changes_made": len(changes),
        "changes_list": changes[:15],
        "original_length": len(text),
        "enhanced_length": len(enhanced),
    }

    return enhanced, info
