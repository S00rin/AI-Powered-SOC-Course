"""Tests for lab's purely synthetic event detector."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from detect_auth_bruteforce import detect

def event(minute, ip="192.0.2.5", action="failure"):
    return {"timestamp": f"2026-01-01T10:{minute:02}:00+00:00", "src_ip": ip, "action": action}

class DetectorTests(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(len(detect([event(i) for i in range(5)])), 1)
    def test_below_threshold(self):
        self.assertEqual(detect([event(i) for i in range(4)]), [])
    def test_success_ignored(self):
        self.assertEqual(detect([event(i, action="success") for i in range(5)]), [])
    def test_outside_window(self):
        self.assertEqual(detect([event(i * 6) for i in range(5)]), [])
    def test_isolated_sources(self):
        events = [event(i, "192.0.2.5") for i in range(5)]
        events += [event(i, "198.51.100.5") for i in range(5)]
        self.assertEqual(len(detect(events)), 2)

if __name__ == "__main__":
    unittest.main()
