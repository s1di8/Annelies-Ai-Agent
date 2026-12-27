# Annelies Status and Planned Work

Checked 2026-12-27.

## Working now
- Chat reader with spam filter, gift priority above CAPS, language adapt.
- Expression caps skill with approved lines.
- TTS wiring: chat_reader -> expression_caps -> tts_engine -> gpu_worker.pick_video.
- Pipeline test: gift becomes sawer state, CAPEK BANGET becomes tired_nyaa.
- GPU worker fallback to cached loops, gift and sawer priority.
- Security, PC companion rules, roadmap, live connector skeleton, scheduler, player skeleton.

## Missing assets, not bugs
- Piper model or local TTS engine is not installed yet, so synthesize can return None safely.
- Reference audio files are not in the repo yet:
  - anne/assets/audio/lalalala_2026-12-27.wav
  - anne/assets/audio/krik_krik_2026-12-27.wav
- Idle loop video is not in the repo yet:
  - anne/assets/loops/idle.mp4
  - anne/assets/loops/blink.mp4
- Empty asset folders need .gitkeep or README files, otherwise Git does not track them.
- Binary audio and video assets are local cache files. Upload them separately if they must live in GitHub.

## Planned work, PR nanti
- Real live chat connector for TikTok and YouTube.
- Saweria webhook or overlay listener into the priority queue.
- Active GPU runner run_lipsync_worker.py through HTTP or webhook.
- Player loop for OBS without flicker between clips.
- Native APK packaging with WebView or Capacitor.
- Test on Ade PC and other low spec PCs.

## Next validation
Run from anne folder:

python3 pipeline_step.py

Expected: gift event uses sawer line, tired caps uses nyaa line, missing TTS or loop files fall back safely without crashing.
