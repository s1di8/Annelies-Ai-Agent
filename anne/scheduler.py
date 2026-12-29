import time

# Priority sawer gift > panic angry > chat > idle, cooldown lalala cricket
PRIORITY = {"sawer": 0, "gift": 0, "panic": 1, "marah": 1, "chat": 2, "idle": 3}
IDLE_LINES = ["Lalalala hunt terus", "krik krik"]
COOLDOWN = 180
last_activity = time.monotonic()
idle_index = 0

def sort_events(events):
    valid = [e for e in events if e.get("type") != "filtered"]
    return sorted(valid, key=lambda e: PRIORITY.get(e.get("type", "idle"), 3))

def maybe_idle(queue):
    global last_activity, idle_index
    now = time.monotonic()
    if queue:
        last_activity = now
        return None
    if now - last_activity < COOLDOWN:
        return None
    line = IDLE_LINES[idle_index % len(IDLE_LINES)]
    idle_index += 1
    last_activity = now
    return {"type": "idle", "reply": line}
