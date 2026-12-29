from pathlib import Path
import hashlib, shutil, subprocess
BASE_DIR=Path(__file__).resolve().parent
AUDIO_ASSET_DIR=BASE_DIR/"assets"/"audio"
OUT_AUDIO_DIR=BASE_DIR/"outputs"/"audio"; OUT_AUDIO_DIR.mkdir(parents=True,exist_ok=True)
REF_AUDIO={k:AUDIO_ASSET_DIR/f"{k}_2026-12-27.wav" for k in ["gift","sawer","capek","shock","marah","panik","sedih","bawel","nyaman"]}
EDGE_TTS_VOICES={"id":"id-ID-GadisNeural","su":"su-ID-TutiNeural","nl":"nl-NL-FennaNeural","en":"en-US-AvaMultilingualNeural"}
REF_AUDIO.update({"rpg":AUDIO_ASSET_DIR/"lalalala_2026-12-27.wav","idle":AUDIO_ASSET_DIR/"krik_krik_2026-12-27.wav"})
def synthesize(text,state="",style="kawaii_soft",speed=0.92,piper_model=None):
    ref=REF_AUDIO.get((state or "").lower())
    if ref and ref.exists():
        dst=OUT_AUDIO_DIR/f"ref_{ref.name}"
        if not dst.exists(): shutil.copy2(ref,dst)
        return dst
    if not (text or "").strip(): return None
    digest=hashlib.sha1(f"{text}|{style}|{speed}".encode()).hexdigest()[:12]
    out=OUT_AUDIO_DIR/f"anne_{style}_{digest}.wav"
    if out.exists(): return out
    lang={"sunda":"su","sundanese":"su","su":"su","dutch":"nl","belanda":"nl","nl":"nl","english":"en","inggris":"en","en":"en"}.get(style,"id")
    if shutil.which("edge-tts"):
        mp3=out.with_suffix(".mp3")
        if mp3.exists(): return mp3
        rate=f"{int(round((speed-1)*100)):+d}%"
        proc=subprocess.run(["edge-tts","--voice",EDGE_TTS_VOICES[lang],f"--rate={rate}","--pitch=+20Hz","--text",text,"--write-media",str(mp3)],capture_output=True)  # style has no edge-tts equivalent, metadata only
        if proc.returncode==0 and mp3.exists(): return mp3
    if piper_model and shutil.which("piper"):
        proc=subprocess.run(["piper","--model",piper_model,"--output_file",str(out)],input=text.encode(),capture_output=True)
        if proc.returncode==0 and out.exists(): return out
    return None
