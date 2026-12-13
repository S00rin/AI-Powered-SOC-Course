"""Generate deterministic synthetic authentication events."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

def generate():
    start = datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
    rows = []
    for i in range(12):
        rows.append({"timestamp": (start + timedelta(seconds=i * 20)).isoformat(), "src_ip": "192.0.2.10", "user": "lab-user", "action": "failure"})
    for i in range(4):
        rows.append({"timestamp": (start + timedelta(seconds=i * 180)).isoformat(), "src_ip": "198.51.100.20", "user": "demo-user", "action": "success" if i == 3 else "failure"})
    return sorted(rows, key=lambda x: x["timestamp"])

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="datasets/synthetic/auth_events.jsonl")
    args = p.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(json.dumps(x) + "\n" for x in generate()), encoding="utf-8")
    print(f"Generated {len(generate())} synthetic events: {output}")
