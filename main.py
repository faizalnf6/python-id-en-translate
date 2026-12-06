import os
import sys
from dotenv import load_dotenv
from deep_translator import GoogleTranslator
from openai import OpenAI
from dictionary import dictionary_translate

load_dotenv()

# ====================== BACKENDS ======================

def translate_with_google(text: str) -> str:
    """Google Translate (free via deep-translator)"""
    try:
        translator = GoogleTranslator(source="id", target="en")
        return translator.translate(text)
    except Exception as e:
        return f"[Google error] {e}"

def translate_with_grok(text: str) -> str:
    """Grok (xAI) API - high quality translation"""
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        return "[Error] XAI_API_KEY not found in .env"

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.x.ai/v1"
    )

    try:
        response = client.chat.completions.create(
            model="grok-3",          # or "grok-3-mini" for cheaper/faster
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional Indonesian to English translator. Translate the user's text accurately and naturally. Only return the English translation, nothing else."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0.2
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[Grok error] {e}"

def translate_with_dictionary(text: str) -> str:
    """Offline dictionary-based translation (word by word)"""
    return dictionary_translate(text)

# ====================== MAIN LOGIC ======================

def translate(text: str, method: str = "google") -> str:
    method = method.lower()
    if method == "google":
        return translate_with_google(text)
    elif method == "grok":
        return translate_with_grok(text)
    elif method in ("dict", "dictionary"):
        return translate_with_dictionary(text)
    else:
        return "[Error] Method must be: google / grok / dictionary"

def interactive_mode():
    print("=" * 55)
    print("  Indonesian → English Translator")
    print("  Methods: google | grok | dictionary")
    print("=" * 55)
    print("Type 'exit' to quit\n")

    while True:
        method = input("Method [google/grok/dictionary]: ").strip().lower() or "google"
        if method == "exit":
            break

        text = input("Indonesian text: ").strip()
        if text.lower() in ("exit", "quit"):
            break
        if not text:
            continue

        result = translate(text, method)
        print(f"\nEnglish : {result}\n")
        print("-" * 55)

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        # CLI usage: python main.py "teks indonesia" google
        text = sys.argv[1]
        method = sys.argv[2]
        print(translate(text, method))
    else:
        interactive_mode()
