import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from app import load_json, analyze_ticket, retrieve_article, ai_ticket_copilot

HOST = "localhost"
PORT = 8001

TICKETS_PATH = "samples/tickets.json"
KB_PATH = "samples/knowledge_base.json"


class Handler(BaseHTTPRequestHandler):

    def _send(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        if self.path == "/" or self.path == "/web/index.html":
            try:
                with open("web/index.html", "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html")
                    self.end_headers()
                    self.wfile.write(f.read())
            except Exception:
                self.send_error(404)
            return

        if self.path.startswith("/web/"):
            try:
                with open(self.path.lstrip("/"), "rb") as f:
                    self.send_response(200)
                    if self.path.endswith(".js"):
                        self.send_header("Content-Type", "application/javascript")
                    elif self.path.endswith(".css"):
                        self.send_header("Content-Type", "text/css")
                    else:
                        self.send_header("Content-Type", "text/plain")
                    self.end_headers()
                    self.wfile.write(f.read())
            except Exception:
                self.send_error(404)
            return

        if self.path == "/api/run":
            tickets = load_json(TICKETS_PATH)
            kb = load_json(KB_PATH)

            result = []
            for t in tickets:
                deterministic = analyze_ticket(t, kb)
                result.append(deterministic)

            self._send(result)
            return

        self.send_error(404)

    def do_POST(self):
        if self.path == "/api/ai-analyst":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode())

            ticket = body["ticket"]

            kb = load_json(KB_PATH)
            deterministic = analyze_ticket(ticket, kb)
            article = retrieve_article(deterministic["category"], kb)

            ai = ai_ticket_copilot(ticket, deterministic, article, "google/gemma-4-e4b")

            self._send(ai)
            return

        if self.path == "/api/chat":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode())

            question = body["question"]

            tickets = load_json(TICKETS_PATH)
            kb = load_json(KB_PATH)

            from local_llm import chat_json

            prompt = f"""
You are a support AI.

Answer based ONLY on this:
{json.dumps({"tickets": tickets, "kb": kb}, indent=2)}

Question: {question}

Return JSON:
{{"answer":"...","evidence":"...","next_action":"..."}}
"""

            try:
                out = chat_json(prompt, model="google/gemma-4-e4b")
                self._send(out)
            except Exception as e:
                self._send({
                    "answer": "AI failed",
                    "evidence": str(e),
                    "next_action": "Check LM Studio"
                })
            return

        self.send_error(404)


if __name__ == "__main__":
    print(f"Server running at http://{HOST}:{PORT}")
    HTTPServer((HOST, PORT), Handler).serve_forever()