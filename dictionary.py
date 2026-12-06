# Simple Indonesian → English vocabulary dictionary
# This is a basic word-by-word translator (not perfect for complex sentences)

VOCAB = {
    # Greetings & common
    "halo": "hello",
    "hai": "hi",
    "selamat": "congratulations / good",
    "pagi": "morning",
    "siang": "afternoon",
    "sore": "evening",
    "malam": "night",
    "apa": "what",
    "kabar": "news",
    "bagaimana": "how",
    "baik": "good",
    "buruk": "bad",
    "ya": "yes",
    "tidak": "no",
    "bukan": "not",
    "terima": "accept / thank",
    "kasih": "love / give",
    "tolong": "please / help",
    "maaf": "sorry",
    "permisi": "excuse me",

    # Pronouns
    "saya": "I",
    "aku": "I",
    "kamu": "you",
    "anda": "you",
    "dia": "he/she",
    "mereka": "they",
    "kita": "we",
    "kami": "we",
    "ini": "this",
    "itu": "that",

    # Common verbs
    "adalah": "is/are",
    "ada": "there is / exist",
    "pergi": "go",
    "datang": "come",
    "makan": "eat",
    "minum": "drink",
    "tidur": "sleep",
    "kerja": "work",
    "belajar": "study / learn",
    "mengajar": "teach",
    "lihat": "see",
    "dengar": "hear",
    "bicara": "speak",
    "katakan": "say",
    "tahu": "know",
    "ingini": "want",
    "bisa": "can",
    "harus": "must",
    "sedang": "currently / -ing",
    "akan": "will",
    "sudah": "already",
    "belum": "not yet",

    # Common nouns
    "rumah": "house",
    "sekolah": "school",
    "kantor": "office",
    "buku": "book",
    "air": "water",
    "makanan": "food",
    "uang": "money",
    "waktu": "time",
    "hari": "day",
    "orang": "person",
    "teman": "friend",
    "keluarga": "family",
    "anak": "child",
    "nama": "name",

    # Questions & others
    "siapa": "who",
    "dimana": "where",
    "kapan": "when",
    "kenapa": "why",
    "bagaimana": "how",
    "berapa": "how many / how much",
    "dan": "and",
    "atau": "or",
    "tapi": "but",
    "karena": "because",
    "jika": "if",
    "dengan": "with",
    "untuk": "for",
    "dari": "from",
    "ke": "to",
    "di": "at / in",
    "pada": "on / at",
}

def dictionary_translate(text: str) -> str:
    """
    Very simple word-by-word translation using the vocabulary dictionary.
    Not accurate for complex grammar, but works as a lightweight offline alternative.
    """
    words = text.lower().replace("?", " ?").replace("!", " !").replace(",", " ,").replace(".", " .").split()
    translated_words = []

    for word in words:
        # Keep punctuation
        if word in ["?", "!", ",", "."]:
            translated_words.append(word)
            continue

        # Look up in dictionary
        translated = VOCAB.get(word, f"[{word}]")  # unknown words marked with []
        translated_words.append(translated)

    return " ".join(translated_words)
