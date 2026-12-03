#!/usr/bin/python3
import json
import socketserver
from datetime import datetime, timezone

HOST = "172.16.42.1"
PORT = 2222
LOG_FILE = "connections.jsonl"

class HoneypotHandler(socketserver.BaseRequestHandler):
    def handle(self):
        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "source_ip": self.client_address[0],
            "source_port": self.client_address[1],
            "destination_ip": HOST,
            "destination_port": PORT,
            "event": "connection_attempt"
        }

        with open(LOG_FILE, "a") as log:
            log.write(json.dumps(event) + "\n")

        print(json.dumps(event), flush=True)

        try:
            self.request.sendall(b"TheForce lab service\r\n")
        except OSError:
            pass

class HoneypotServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

with HoneypotServer((HOST, PORT), HoneypotHandler) as server:
    print(f"TheForce honeypot listening on {HOST}:{PORT}", flush=True)
    server.serve_forever()
