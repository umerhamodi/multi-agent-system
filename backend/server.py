"""AgentOps HQ backend — stdlib only. Serves the dashboard + REST API with JSON persistence.
Run: python3 backend/server.py  → http://localhost:8787
API: GET /api/health · GET/PUT /api/state · POST /api/heartbeat {"agent":"a1"}
"""
import json, os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = Path(os.environ.get("AGENTOPS_STORE", ROOT / "backend" / "state.json"))

def load():
    if STORE.exists():
        return json.loads(STORE.read_text())
    return {"agents": [], "goals": [], "tasks": [], "approvals": [], "routines": [], "activity": []}

def save(state):
    STORE.write_text(json.dumps(state, indent=2))

def heartbeat(state, agent_id):
    """Run one agent heartbeat: complete its next open task within budget, else pause + approval."""
    agent = next((a for a in state["agents"] if a["id"] == agent_id), None)
    if not agent:
        return {"ok": False, "error": "agent not found"}
    if agent.get("status") != "active":
        return {"ok": True, "result": "skipped-paused"}
    task = next((t for t in state["tasks"] if t.get("agent") == agent_id and t.get("status") != "done"), None)
    if not task:
        return {"ok": True, "result": "no-open-tasks"}
    cost = float(task.get("cost", 1))
    if agent.get("spent", 0) + cost > agent.get("budget", 0):
        agent["status"] = "paused"
        state["approvals"].insert(0, {"id": "ap-" + task["id"], "title": f"{agent['name']} budget limit hit",
            "detail": f"Task '{task['title']}' needs ${cost}.", "status": "pending"})
        save(state)
        return {"ok": True, "result": "budget-paused"}
    agent["spent"] = round(agent.get("spent", 0) + cost, 2)
    task["status"] = "done"
    task["output"] = f"{agent['name']} completed '{task['title']}'. Cost ${cost}."
    save(state)
    return {"ok": True, "result": "task-completed", "task": task["id"]}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)
    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            return self._json({"ok": True, "service": "agentops-hq"})
        if self.path == "/api/state":
            return self._json(load())
        return super().do_GET()
    def do_PUT(self):
        if self.path == "/api/state":
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            save(data)
            return self._json({"ok": True})
        return self._json({"ok": False}, 404)
    def do_POST(self):
        if self.path == "/api/heartbeat":
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            return self._json(heartbeat(load(), data.get("agent", "")))
        return self._json({"ok": False}, 404)
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8787"))
    print(f"AgentOps HQ → http://localhost:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
