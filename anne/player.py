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
        elif self.path == "/camera":
            body = CAMERA_HTML.encode(); ctype = "text/html"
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

# Camera sensor page: face tracking in browser, Anne follows blink/mouth/head.
CAMERA_HTML = """<!doctype html><meta charset=utf-8><title>Anne Camera</title>
<style>body{margin:0;background:transparent;font-family:sans-serif;text-align:center}
#anne{max-width:90vw;max-height:85vh;transition:transform .12s}
#cam{position:fixed;right:8px;bottom:8px;width:120px;opacity:.35;border-radius:12px}</style>
<video id=anne autoplay muted loop playsinline src="/loops/idle.webm"></video>
<video id=cam autoplay muted playsinline></video>
<script type="module">
import { FaceLandmarker, FilesetResolver } from "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14";
const cam = document.getElementById('cam'), anne = document.getElementById('anne');
const stream = await navigator.mediaDevices.getUserMedia({video:{facingMode:'user'}});
cam.srcObject = stream;
const vision = await FilesetResolver.forVisionTasks("https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm");
const landmarker = await FaceLandmarker.createFromOptions(vision, {
  baseOptions:{modelAssetPath:"https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"},
  runningMode:"VIDEO", numFaces:1, outputFaceBlendshapes:true});
let lastMode='';
function loop(){
  const r = landmarker.detectForVideo(cam, performance.now());
  const shapes = r.faceBlendshapes?.[0]?.categories || [];
  const get = n => shapes.find(s=>s.categoryName===n)?.score || 0;
  const blink = Math.max(get('eyeBlinkLeft'), get('eyeBlinkRight'));
  const mouth = get('jawOpen');
  const smile = Math.max(get('mouthSmileLeft'), get('mouthSmileRight'));
  const pts = r.faceLandmarks?.[0];
  let mode = 'idle', tilt = 0, shift = 0;
  if (pts) {
    tilt = (pts[234].y - pts[454].y) * 40;
    shift = (pts[1].x - 0.5) * 60;
  }
  if (blink > 0.55) mode = 'blink';
  else if (mouth > 0.35) mode = 'talking';
  else if (smile > 0.45) mode = 'gift';
  anne.style.transform = `translateX(${shift}px) rotate(${tilt}deg)`;
  if (mode !== lastMode) { lastMode = mode; anne.src = `/loops/${mode}.webm`; anne.play().catch(()=>{}); }
  requestAnimationFrame(loop);
}
loop();
</script>"""
