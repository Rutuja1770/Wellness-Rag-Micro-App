UNSAFE_KEYWORDS = [
    "pain", "injury", "cure", "diagnose",
    "medicine", "treatment", "therapy",
    "depression", "anxiety", "pregnant"
]

def is_unsafe(query: str) -> bool:
    return any(word in query.lower() for word in UNSAFE_KEYWORDS)
