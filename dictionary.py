import re

VOCAB = {
    "halo": "hello", "hai": "hi", "selamat": "congratulations / good",
    "pagi": "morning", "siang": "afternoon", "sore": "evening", "malam": "night",
    "apa": "what", "kabar": "news", "bagaimana": "how", "baik": "good", "buruk": "bad",
    "ya": "yes", "tidak": "no", "bukan": "not", "terima": "accept / thank",
    "kasih": "love / give", "tolong": "please / help", "maaf": "sorry", "permisi": "excuse me",
    "saya": "I", "aku": "I", "kamu": "you", "anda": "you", "dia": "he/she",
    "mereka": "they", "kita": "we", "kami": "we", "ini": "this", "itu": "that",
    "adalah": "is/are", "ada": "there is / exist", "pergi": "go", "datang": "come",
    "makan": "eat", "minum": "drink", "tidur": "sleep", "kerja": "work",
    "belajar": "study / learn", "mengajar": "teach", "lihat": "see", "dengar": "hear",
    "bicara": "speak", "katakan": "say", "tahu": "know", "ingini": "want",
    "bisa": "can", "harus": "must", "sedang": "currently / -ing", "akan": "will",
    "sudah": "already", "belum": "not yet", "rumah": "house", "sekolah": "school",
    "kantor": "office", "buku": "book", "air": "water", "makanan": "food",
    "uang": "money", "waktu": "time", "hari": "day", "orang": "person",
    "teman": "friend", "keluarga": "family", "anak": "child", "nama": "name",
    "siapa": "who", "dimana": "where", "kapan": "when", "kenapa": "why",
    "berapa": "how many / how much", "dan": "and", "atau": "or", "tapi": "but",
    "karena": "because", "jika": "if", "dengan": "with", "untuk": "for",
    "dari": "from", "ke": "to", "di": "at / in", "pada": "on / at",
}


def dictionary_translate(text: str) -> str:
    """Perform a simple word-by-word dictionary translation."""
    if not isinstance(text, str):
        return ""

    pieces = re.findall(r"[^\w]+|\w+", text.lower(), flags=re.UNICODE)
    translated = []

    for piece in pieces:
        if piece.isspace() or not piece.strip():
            continue
        if re.fullmatch(r"[^\w]+", piece, flags=re.UNICODE):
            translated.append(piece)
        else:
            translated.append(VOCAB.get(piece, f"[{piece}]"))

    return re.sub(r"\s+([,.!?;:)])", r"\1", " ".join(translated))
