import time
from .logging import get_logger
from .config import Settings
from .detectors.ddos import SlidingWindowDDoS
from .actions.mitigate import Blocklist
from .intel.bus import IntelBus

def run(settings: Settings):
    log = get_logger("sentinel.engine", settings.logging.level, settings.logging.json_logs)
    ddos = SlidingWindowDDoS(
        settings.detector_ddos.max_reqs, settings.detector_ddos.window_s
    )
    bl = Blocklist(settings.detector_ddos.ban_seconds)
    bus = IntelBus(
        settings.network.inbound_sub, settings.network.intel_pub,
        settings.network.topic_in, settings.network.topic_out
    )
    log.info("engine started")

    while True:
        data = bus.recv_traffic()  # {"ip": "...", "ts": float}
        ip = data.get("ip", "0.0.0.0")
        ts = data.get("ts", time.time())
        if bl.is_blocked(ip):
            bus.publish_intel({"type": "drop", "ip": ip, "reason": "blocked"})
            continue
        decision = ddos.observe(ip, ts)
        if decision.action == "block":
            bl.block(ip)
            bus.publish_intel({"type": "ban", "ip": ip, "reason": decision.reason, "hits": decision.hits})
            log.warning(f"ban {ip} {decision.reason} hits={decision.hits}")
        else:
            bus.publish_intel({"type": "allow", "ip": ip, "hits": decision.hits})
