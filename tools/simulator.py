import zmq, time, json, random, argparse

parser = argparse.ArgumentParser()
parser.add_argument("--pub", default="tcp://127.0.0.1:7001")
parser.add_argument("--topic", default="traffic")
parser.add_argument("--attack-ip", default="203.0.113.66")
parser.add_argument("--bg-ips", type=int, default=50)
args = parser.parse_args()

ctx = zmq.Context.instance()
pub = ctx.socket(zmq.PUB)
pub.bind(args.pub)
topic = args.topic.encode()

ips = [f"192.0.2.{i}" for i in range(1, args.bg_ips)] + [args.attack_ip]

print("simulator emitting traffic …")
while True:
    ip = random.choices(ips, weights=[1]*(len(ips)-1) + [60])[0]  # heavy weight to attack-ip
    msg = json.dumps({"ip": ip, "ts": time.time()}).encode()
    pub.send_multipart([topic, msg])
    time.sleep(0.01)
