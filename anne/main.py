import queue, shutil, subprocess, threading, time
from anne_brain import anne_reply
from chat_reader import handle, chat_queue, is_spam
from anne_light import trigger_expression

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

def ngomong(teks):
    print("Anne:", teks)
    if shutil.which("edge-tts") and shutil.which("mpv"):
        ok = subprocess.run(["edge-tts", "--voice", "id-ID-GadisNeural",
            "--pitch=+8Hz", "--rate=-8%", "--text", teks,
            "--write-media", "anne.mp3"]).returncode == 0
        if ok:
            subprocess.run(["mpv", "--really-quiet", "anne.mp3"])

def proses(teks):
    gift = teks.startswith("gift:")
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
        else:
            jawab = anne_reply(event["user"], event["msg"], event["lang"], jawab)
            if is_spam(jawab):
                jawab = "Hehe, Anne skip dulu yang itu ya."
        ngomong(jawab)
        terakhir = time.monotonic()
    elif time.monotonic() - terakhir >= 180:
        ngomong(trigger_expression("idle"))
        terakhir = time.monotonic()

    time.sleep(0.1)
