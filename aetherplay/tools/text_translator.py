"""Text Translator – demo translator with language detection."""

DEMO_TRANSLATIONS = {
    ("hello", "Vietnamese"): "Xin chào",
    ("thank you", "Vietnamese"): "Cảm ơn bạn",
    ("how are you", "Vietnamese"): "Bạn khỏe không",
    ("goodbye", "Vietnamese"): "Tạm biệt",
    ("hello", "French"): "Bonjour",
    ("thank you", "French"): "Merci",
    ("goodbye", "French"): "Au revoir",
    ("hello", "Spanish"): "Hola",
    ("thank you", "Spanish"): "Gracias",
    ("goodbye", "Spanish"): "Adiós",
    ("hello", "Japanese"): "こんにちは",
    ("thank you", "Japanese"): "ありがとう",
    ("hello", "Korean"): "안녕하세요",
    ("hello", "German"): "Hallo",
    ("hello", "Chinese"): "你好",
}


def translate_text(text: str, source_lang: str, target_lang: str) -> tuple[str, dict]:
    """Translate text between languages (demo mode with pattern matching)."""
    if not text or not text.strip():
        return "Please enter text to translate.", {}

    text_lower = text.strip().lower().rstrip(".!?")

    # Check demo translations
    translated = DEMO_TRANSLATIONS.get((text_lower, target_lang))

    if translated:
        result = translated
        method = "dictionary_match"
    else:
        # Simulate translation with markers
        lang_markers = {
            "Vietnamese": "[VN]", "French": "[FR]", "Spanish": "[ES]",
            "German": "[DE]", "Japanese": "[JA]", "Korean": "[KO]",
            "Chinese": "[ZH]", "English": "[EN]",
        }
        marker = lang_markers.get(target_lang, "[??]")
        result = f"{marker} {text}"
        method = "passthrough_demo"
        if target_lang != "English":
            result += f"\n\n💡 Note: For production translation, connect an API (Google Translate, DeepL, etc.)"

    info = {
        "source_language": source_lang,
        "target_language": target_lang,
        "character_count": len(text),
        "word_count": len(text.split()),
        "method": method,
    }

    return result, info
