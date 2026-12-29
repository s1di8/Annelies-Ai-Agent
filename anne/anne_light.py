import time, random

EXPRESSIONS = {"gift":"Makasih ya kakak giftnya, ih baek banget","capek":"Nyaa Anne capek","shock":"Oh... Noo...","marah":"Kakak dengarkan Anne dulu, jangan ngeyel","rpg":"Lalalala hunt terus","idle":"krik krik"}
IDLE_COOLDOWN_SEC = 180
next_blink = 0.0
last_activity = time.monotonic()

def trigger_expression(key):
    global last_activity
    if key != "idle":
        last_activity = time.monotonic()
    text = EXPRESSIONS.get(key, EXPRESSIONS["idle"])
    print(f"[STATE:{key.upper()}] Anne: {text}")
    return text

def tick(now=None, active_mode="idle"):
    global next_blink, last_activity
    now = time.monotonic() if now is None else now
    if now >= next_blink:
        print("[BLINK] mata kedip")
        next_blink = now + random.uniform(4.0, 6.0)
    if active_mode == "idle" and now - last_activity >= IDLE_COOLDOWN_SEC:
        trigger_expression("idle")
        last_activity = now

if __name__ == "__main__":
    print("Annelies light ready:", list(EXPRESSIONS))
    trigger_expression("gift")
    trigger_expression("rpg")
    try:
        while True:
            tick()
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("Bye!")
