"""Minimal educational sliding-window detector; not production-ready."""
import argparse
import json
from collections import defaultdict, deque
from datetime import datetime

def detect(events, threshold=5, window_seconds=300):
    if threshold <= 0 or window_seconds <= 0:
        raise ValueError("threshold/window must be positive")
    queue = defaultdict(deque)
    alerts = []
    cooldown = {}
    for e in sorted(events, key=lambda x: x["timestamp"]):
        if e.get("action") != "failure":
            continue
        ip = e["src_ip"]
        now = datetime.fromisoformat(e["timestamp"])
        q = queue[ip]
        while q and (now - q[0]).total_seconds() > window_seconds:
            q.popleft()
        q.append(now)
        if len(q) >= threshold and (ip not in cooldown or (now - cooldown[ip]).total_seconds() > window_seconds):
            alerts.append({"src_ip": ip, "count": len(q), "last_seen": e["timestamp"]})
            cooldown[ip] = now
    return alerts

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--threshold", type=int, default=5)
    p.add_argument("--window-seconds", type=int, default=300)
    a = p.parse_args()
    with open(a.input, encoding="utf-8") as f:
        events = [json.loads(line) for line in f if line.strip()]
    print(json.dumps(detect(events, a.threshold, a.window_seconds), indent=2))
