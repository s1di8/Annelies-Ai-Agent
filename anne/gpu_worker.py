# GPU motion 3 paths, HP trigger webhook, worker Colab/Kaggle/PC GPU
def idle_loop(): return {"type":"idle_loop","file":"idle.mp4","loop":True}
def expression_clip(state): return {"type":"expression","state":state,"file":f"{state}.mp4"}
def talking_clip(image,audio_wav): return {"type":"talking","image":image,"audio":audio_wav,"engine":"LivePortrait+SadTalker/JoyVASA","output":"talking.mp4"}
if __name__=="__main__": print(idle_loop(),expression_clip("gift"),talking_clip("anne.png","tts.wav"))
