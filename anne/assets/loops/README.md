# Loop Assets

Local cached loop videos.

Expected files:
- idle.mp4, blink and breathing idle loop, render once on GPU
- blink.mp4, short blink loop if separate

If the GPU worker is offline, pick_video falls back to these local loops so the stream does not die.
Binary mp4 files are local cache assets and may not be committed to GitHub.
Approved blink 2026-12-27: use Anne avatar idle animation from the app, natural eye blink at loop end. Zip v3 assets.
Transparent background: idle.webm and blink.webm use VP9 alpha, no white background, for OBS overlay.

Expression pack 2026-12-27: gift, capek, shock, marah, rpg, nyaman, talking, joget, shooter transparent WebM loops.
