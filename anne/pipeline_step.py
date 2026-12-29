from chat_reader import handle as read_chat
from expression_caps import APPROVED_LINES, detect_caps_emotion
from tts_engine import synthesize
from gpu_worker import pick_video
from anne_brain import anne_reply
def run_event(user,msg,gift=False,platform="tiktok",region="id"):
    ev=read_chat(user,msg,gift,platform,region)
    if ev["type"]=="filtered": return {"event":ev,"audio":None,"video":str(pick_video("idle",None))}
    if ev["type"] in ("gift","sawer"):
        state="sawer"; line,meta=APPROVED_LINES["sawer"]; reply=f"{line} {user}."
    else:
        state=detect_caps_emotion(msg)
        if state in APPROVED_LINES:
            line,meta=APPROVED_LINES[state]; reply=line
        else:
            meta={"speed":1.0,"style":"kawaii_soft"}; reply=anne_reply(ev["user"],msg,ev.get("lang","id"),fallback=ev["reply"])
    wav=synthesize(reply,state,meta["style"],meta["speed"])
    return {"event":ev,"state":state,"reply":reply,"audio":str(wav) if wav else None,"video":str(pick_video(state,str(wav) if wav else None))}
if __name__=="__main__": print(run_event("kakak","sawer dong",True)); print(run_event("budi","CAPEK BANGET",False))
