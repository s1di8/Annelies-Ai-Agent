# Priority sawer gift > panic angry > chat > idle, cooldown lalala cricket
PRIORITY={"sawer":0,"gift":0,"panic":1,"marah":1,"chat":2,"idle":3}
def sort_events(events): return sorted(events,key=lambda e:PRIORITY.get(e.get("type","idle"),3))
