import zmq, json

class IntelBus:
    """ZeroMQ PUB for outgoing intel; SUB for inbound traffic stream."""
    def __init__(self, inbound_sub: str, intel_pub: str, topic_in: str, topic_out: str):
        self.ctx = zmq.Context.instance()
        # inbound
        self.sub = self.ctx.socket(zmq.SUB)
        self.sub.connect(inbound_sub)
        self.sub.setsockopt_string(zmq.SUBSCRIBE, topic_in)
        # outbound
        self.pub = self.ctx.socket(zmq.PUB)
        self.pub.bind(intel_pub)
        self.topic_in, self.topic_out = topic_in, topic_out

    def recv_traffic(self):
        topic, msg = self.sub.recv_multipart()
        data = json.loads(msg.decode("utf-8"))
        return data  # expects {"ip": "...", "ts": float}

    def publish_intel(self, intel: dict):
        self.pub.send_multipart([self.topic_out.encode(), json.dumps(intel).encode()])
