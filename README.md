# SentinelIR

Automated Incident Response: monitors traffic, detects DDoS via sliding window, shares intel over ZeroMQ, and blocks abusive IPs.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
# terminal 1
python tools/simulator.py
# terminal 2
sentinel-ir run-engine --config config.example.toml
