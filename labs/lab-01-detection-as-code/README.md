# Lab 01: Authentication Failure Burst

**Purpose:** Generate synthetic authentication logs, detect suspicious bursts, inspect false positives and link findings to a Splunk teaching query.

**Prerequisite:** Python 3.10+; no internet access, GPU, Docker, credentials, or Splunk needed.

Run from repository root:

```bash
python scripts/generate_auth_events.py --output datasets/synthetic/auth_events.jsonl
python scripts/detect_auth_bruteforce.py --input datasets/synthetic/auth_events.jsonl --threshold 5 --window-seconds 300
python -m unittest discover -s tests -v
```

**Expected:** one alert for synthetic source `192.0.2.10`, with 5 failures over the configured 300-second sliding window. Compare against [illustrative SPL](../../detections/splunk/auth_failure_burst.spl).

## Student questions
1. What evidence caused the alert?
2. Which alternate explanations might create failures?
3. What differs between fixed Splunk time buckets and rolling event-time windows?
4. Which identity, endpoint or network events would strengthen this finding?

**Cleanup:** delete the generated `datasets/synthetic/auth_events.jsonl`. No stateful services are installed and no real hosts are contacted.
