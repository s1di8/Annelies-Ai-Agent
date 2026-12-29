# TikTokLive Comment/Gift, pytchat YouTube, Saweria webhook skeleton
from chat_reader import handle, chat_queue
def on_tiktok_comment(user,msg): return handle(user,msg,platform="tiktok")
def on_tiktok_gift(user,msg=""): return handle(user,msg,gift=True,platform="tiktok")
def on_youtube_chat(user,msg,superchat=False): return handle(user,msg,gift=superchat,platform="youtube")
def on_saweria(payload):
    user=payload.get("donator_name","kakak"); amount=payload.get("amount_raw",0); msg=payload.get("message","")
    event=handle(user,msg,gift=True,platform="saweria"); event["type"]="sawer"; event["amount"]=amount; return event
if __name__=="__main__":
    print(on_tiktok_gift("kakak")); print(on_saweria({"donator_name":"udin","amount_raw":10000,"message":"semangat"}))

# Saweria verification, Python version of saweria-webhook-express method.
# Stream key local in .env, never in Git.
import hmac, hashlib
def saweria_valid(p, signature, stream_key):
    data = "".join(str(p.get(k, "")) for k in
        ("version", "id", "amount_raw", "donator_name", "donator_email"))
    expected = hmac.new(stream_key.encode(), data.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature or "")
