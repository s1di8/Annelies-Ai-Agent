import re
from collections import deque
SPAM_PATTERNS=(r"https?://",r"t\.me/",r"wa\.me/",r"free\s*(gift|coin|robux|airdrop)",r"(.)\1{6,}")
chat_queue=deque(maxlen=50)
def is_spam(msg):
    text=(msg or "").strip().lower()
    return True if not text else any(re.search(p,text) for p in SPAM_PATTERNS)
def adapt_language(msg,region="id"):
    text=(msg or "").lower()
    words=re.findall(r"\w+",text)
    if region=="en" or any(w in words for w in ("hi","hello","hey","pls","why")): return "en"
    if region=="su" or any(w in words for w in ("kumaha","mangga","punten","nuhun","sae")): return "su"
    return "id"
def handle(user,msg,gift=False,platform="tiktok",region="id"):
    clean_user=(user or "").strip()[:25]
    if not clean_user or is_spam(clean_user): clean_user="kakak"
    clean_msg=" ".join((msg or "").split())
    if gift:
        reply=f"Makasih ya {clean_user} giftnya, ih baek banget"; event={"platform":platform,"user":clean_user,"type":"gift","reply":reply,"ai_label":True}; chat_queue.append(event); return event
    if is_spam(clean_msg): return {"platform":platform,"user":clean_user,"type":"filtered","reply":None,"ai_label":True}
    lang=adapt_language(clean_msg,region)
    reply=f"Hey {clean_user}, Anne read your message: {clean_msg}" if lang=="en" else f"Wilujeng {clean_user}, ku Anne dibaca nya: {clean_msg}" if lang=="su" else f"Halo {clean_user}, Anne baca ya: {clean_msg}"
    event={"platform":platform,"user":clean_user,"type":"chat","lang":lang,"reply":reply,"ai_label":True}; chat_queue.append(event); return event
if __name__=="__main__":
    print(handle("kakak","halo",True)); print(handle("udin","kumaha damang?",False,region="su")); print(handle("bot","claim free airdrop at https://example.com",False))
