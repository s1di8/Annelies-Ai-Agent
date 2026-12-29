# Anne player: webm loops, idle fades out when no chat, gift/chat brings her back.
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json, threading, time

BASE = Path(__file__).resolve().parent
LOOPS = BASE / "assets" / "loops"
STATE = {"mode": "idle", "text": "", "until": 0, "last_chat": time.time()}
IDLE_FADE_SEC = 30

def set_state(mode, text="", hold=6):
    STATE.update(mode=mode, text=text, until=time.time() + hold, last_chat=time.time())

def current():
    now = time.time()
    if STATE["mode"] != "idle" and now > STATE["until"]:
        STATE["mode"] = "idle"; STATE["text"] = ""
    visible = not (STATE["mode"] == "idle" and now - STATE["last_chat"] > IDLE_FADE_SEC)
    return {"mode": STATE["mode"], "text": STATE["text"], "visible": visible,
            "video": f"/loops/{STATE['mode']}.webm"}

HTML = """<!doctype html><meta charset=utf-8><title>Anne</title>
<style>body{margin:0;background:transparent;font-family:sans-serif;text-align:center}
#anne{max-width:90vw;max-height:85vh;transition:opacity 1.2s}
#txt{font-size:22px;color:#fff;text-shadow:0 2px 8px #000;min-height:30px}</style>
<video id=anne autoplay muted loop playsinline></video><div id=txt></div>
<script>
let cur='';
async function tick(){
  const s = await (await fetch('/state')).json();
  const v = document.getElementById('anne');
  v.style.opacity = s.visible ? 1 : 0;
  document.getElementById('txt').textContent = s.text || '';
  if (cur !== s.video) { cur = s.video; v.src = s.video; v.play().catch(()=>{}); }
}
setInterval(tick, 500); tick();
</script>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/":
            body = HTML.encode(); ctype = "text/html"
        elif self.path == "/state":
            body = json.dumps(current()).encode(); ctype = "application/json"
        elif self.path.startswith("/loops/"):
            f = LOOPS / Path(self.path).name
            if not f.exists():
                f = LOOPS / "idle.webm"
            body = f.read_bytes(); ctype = "video/webm"
        else:
            self.send_response(404); self.end_headers(); return
        self.send_response(200); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(n) or b"{}")
        set_state(data.get("mode", "idle"), data.get("text", ""), data.get("hold", 6))
        body = b'{"ok":true}'
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

def serve(port=8000):
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()

if __name__ == "__main__":
    print("Anne player http://127.0.0.1:8000")
    serve()
