import queue, shutil, subprocess, threading, time
from anne_brain import anne_reply
from chat_reader import handle, chat_queue, is_spam
from anne_light import trigger_expression
from tts_engine import synthesize
import json, urllib.request

def player_state(mode, text='', hold=8):
    try:
        data=json.dumps({'mode':mode,'text':text,'hold':hold}).encode()
        req=urllib.request.Request('http://127.0.0.1:8000/state',data=data,headers={'Content-Type':'application/json'})
        urllib.request.urlopen(req,timeout=1)
    except Exception:
        pass

inbox = queue.Queue()

def baca_input():
    while True:
        try:
            teks = input()
        except EOFError:
            teks = "exit"
        inbox.put(teks)
        if teks == "exit":
            break

def ngomong(teks, state=""):
    print("Anne:", teks)
    path = synthesize(teks, state=state)
    if path and shutil.which("mpv"):
        subprocess.run(["mpv", "--really-quiet", str(path)])

def proses(teks):
    low = teks.lower()
    gift = low.startswith("gift:") or "gift" in low
    msg = teks.removeprefix("gift:").strip()[:200]
    event = handle("kakak", msg, gift=gift)
    if event["type"] != "filtered":
        event["msg"] = msg

threading.Thread(target=baca_input, daemon=True).start()
print("Ketik chat, 'gift: mawar' buat tes gift, 'exit' buat keluar")
terakhir = time.monotonic()

while True:
    while not inbox.empty():
        teks = inbox.get()
        if teks == "exit":
            raise SystemExit
        proses(teks)

    if chat_queue:
        event = min(chat_queue, key=lambda e: 0 if e["type"] == "gift" else 1)
        chat_queue.remove(event)
        jawab = event["reply"]
        if event["type"] == "gift":
            trigger_expression("gift")
            player_state("gift", jawab, hold=10)
        else:
            jawab = anne_reply(event["user"], event["msg"], event["lang"], jawab)
            if is_spam(jawab):
                jawab = "Hehe, Anne skip dulu yang itu ya."
        if event["type"] != "gift":
            player_state("talking", jawab, hold=8)
        ngomong(jawab, "gift" if event["type"] == "gift" else "")
        terakhir = time.monotonic()
    elif time.monotonic() - terakhir >= 180:
        ngomong(trigger_expression("idle"), "idle")
        terakhir = time.monotonic()

    time.sleep(0.1)
