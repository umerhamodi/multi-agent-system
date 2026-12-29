import os, sys, tempfile
os.environ["AGENTOPS_STORE"] = tempfile.mktemp(suffix=".json")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
import server

def state(budget=50, spent=0):
    return {"agents": [{"id": "a1", "name": "Nova", "role": "CEO", "budget": budget, "spent": spent, "status": "active"}],
            "goals": [], "tasks": [{"id": "t1", "title": "Ship it", "agent": "a1", "status": "todo", "cost": 3}],
            "approvals": [], "routines": [], "activity": []}

def test_heartbeat_completes_task_and_charges_budget():
    s = state(); server.save(s)
    r = server.heartbeat(server.load(), "a1")
    assert r["result"] == "task-completed"
    s = server.load()
    assert s["tasks"][0]["status"] == "done" and s["agents"][0]["spent"] == 3

def test_budget_limit_pauses_and_requests_approval():
    s = state(budget=2); server.save(s)
    r = server.heartbeat(server.load(), "a1")
    assert r["result"] == "budget-paused"
    s = server.load()
    assert s["agents"][0]["status"] == "paused" and s["approvals"][0]["status"] == "pending"

def test_unknown_agent():
    assert server.heartbeat(state(), "nope")["ok"] is False

if __name__ == "__main__":
    test_heartbeat_completes_task_and_charges_budget()
    test_budget_limit_pauses_and_requests_approval()
    test_unknown_agent()
    print("3 tests passed")
