# Loop Assets

Local cached loop videos.

Expected files:
- idle.mp4, blink and breathing idle loop, render once on GPU
- blink.mp4, short blink loop if separate

If the GPU worker is offline, pick_video falls back to these local loops so the stream does not die.
Binary mp4 files are local cache assets and may not be committed to GitHub.
