import re

APPROVED_LINES = {
    "sawer": ("Makasih ya... ih, baek banget", {"speed": 0.85, "style": "kawaii_soft"}),
    "tired_nyaa": ("Nyaa... Anne capek", {"speed": 0.82, "style": "cat_girl_slow"}),
    "tired_aiyah": ("Aiya...", {"speed": 0.8, "style": "slow_hayah"}),
}

def detect_caps_emotion(msg):
    msg = msg or ""
    # Gift/sawer priority above CAPS, donation caps must not become tired/angry.
    if re.search(r"\b(SAWER|GIFT)\b", msg, flags=re.IGNORECASE):
        return "sawer"
    if re.search(r"\bCAPEK\b", msg, flags=re.IGNORECASE):
        return "tired_nyaa"
    if re.search(r"\bAIYA+H*\b", msg, flags=re.IGNORECASE):
        return "tired_aiyah"
    return None

def get_line(msg):
    key = detect_caps_emotion(msg)
    return APPROVED_LINES[key] if key else None
