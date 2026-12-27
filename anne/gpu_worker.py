import os
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent
LOOP_DIR=BASE_DIR/"assets"/"loops"
OUT_DIR=BASE_DIR/"outputs"
OUT_DIR.mkdir(parents=True,exist_ok=True)
def pick_video(state,audio_path=None):
    state=(state or "idle").lower()
    state={"sawer":"gift","tired_nyaa":"capek","tired":"capek","angry":"marah","happy":"gift"}.get(state,state)
    if audio_path and os.path.exists(audio_path):
        out_mp4=OUT_DIR/f"talk_{state}.mp4"
        if out_mp4.exists(): return out_mp4
    for ext in ("webm","mp4"):
        cached=LOOP_DIR/f"{state}.{ext}"
        if cached.exists(): return cached
    for ext in ("webm","mp4"):
        fallback=LOOP_DIR/f"idle.{ext}"
        if fallback.exists(): return fallback
    return LOOP_DIR/"idle.webm"
if __name__=="__main__": print("GPU worker ready. Default loop:",pick_video("idle"))

def pick_from_event(event,audio_path=None):
    # gift/sawer priority above caps
    state="gift" if event.get("type") in ("gift","sawer") else event.get("type","idle")
    return pick_video(state,audio_path)
