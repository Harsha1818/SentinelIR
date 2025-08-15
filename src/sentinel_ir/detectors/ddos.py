import time
from collections import deque, defaultdict
from dataclasses import dataclass
from typing import Optional

@dataclass
class DDoSDecision:
    ip: str
    action: str   # "allow" | "block"
    reason: str
    hits: int

class SlidingWindowDDoS:
    """Same behavior goal as NETRA's DDoS threshold/time-window idea, rewritten."""
    def __init__(self, max_reqs: int, window_s: int):
        self.max_reqs = max_reqs
        self.window_s = window_s
        self.buckets = defaultdict(deque)  # ip -> timestamps

    def observe(self, ip: str, ts: Optional[float] = None) -> DDoSDecision:
        now = time.time() if ts is None else ts
        q = self.buckets[ip]
        q.append(now)
        # trim to window
        boundary = now - self.window_s
        while q and q[0] < boundary:
            q.popleft()
        if len(q) > self.max_reqs:
            return DDoSDecision(ip, "block", f"rate>{self.max_reqs}/ {self.window_s}s", len(q))
        return DDoSDecision(ip, "allow", "ok", len(q))