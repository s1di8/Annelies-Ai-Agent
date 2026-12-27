import re
APPROVED_LINES={"sawer":("Makasih ya... ih, baek banget",{"speed":0.85,"style":"kawaii_soft"}),"tired_nyaa":("Nyaa... Anne capek",{"speed":0.82,"style":"cat_girl_slow"}),"tired_aiyah":("Aiya...",{"speed":0.8,"style":"slow_hayah"})}
def detect_caps_emotion(msg):
    upper=(msg or "").upper()
    if "CAPEK" in upper: return "tired_nyaa"
    return "nyaman"
