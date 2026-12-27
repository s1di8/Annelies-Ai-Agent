import time, random
EXPRESSIONS={"gift":"Makasih ya kakak giftnya, ih baek banget","capek":"Nyaa Anne capek","shock":"Oh... Noo...","marah":"Kakak dengarkan Anne dulu, jangan ngeyel","rpg":"Lalalala hunt terus","idle":"krik krik"}
IDLE_COOLDOWN_SEC=180
last_idle_time=0.0
last_blink_time=0.0
def trigger_expression(key):
    text=EXPRESSIONS.get(key,EXPRESSIONS["idle"]); print(f"[STATE:{key.upper()}] Anne: {text}"); return text
def tick(now=None,active_mode="idle"):
    global last_idle_time,last_blink_time
    now=now or time.time()
    if now-last_blink_time>=random.uniform(4.0,6.0):
        print("[BLINK] mata kedip"); last_blink_time=now
    if active_mode=="idle" and now-last_idle_time>=IDLE_COOLDOWN_SEC:
        trigger_expression("idle"); last_idle_time=now
if __name__=="__main__":
    print("Annelies light ready:",list(EXPRESSIONS.keys())); trigger_expression("gift"); trigger_expression("rpg"); tick(active_mode="idle")
