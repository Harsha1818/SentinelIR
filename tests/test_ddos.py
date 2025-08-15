from sentinel_ir.detectors.ddos import SlidingWindowDDoS

def test_ddos_allows_then_blocks():
    d = SlidingWindowDDoS(max_reqs=3, window_s=1)
    ip = "1.2.3.4"
    for i in range(3):
        assert d.observe(ip).action == "allow"
    assert d.observe(ip).action == "block"
