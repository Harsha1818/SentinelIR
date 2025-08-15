import time

class Blocklist:
    def __init__(self, ban_seconds: int):
        self.ban = ban_seconds
        self.blocked: dict[str, float] = {}

    def block(self, ip: str):
        self.blocked[ip] = time.time() + self.ban

    def is_blocked(self, ip: str) -> bool:
        exp = self.blocked.get(ip)
        if not exp: 
            return False
        if time.time() > exp:
            del self.blocked[ip]
            return False
        return True
