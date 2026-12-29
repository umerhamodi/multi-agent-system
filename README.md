# AgentOps HQ — Manage Your AI Agent Company

![screenshot](assets/screenshot.svg)

**Live app:** https://umerhamodi.github.io/multi-agent-system/

## Problem
Teams running many AI agents lose track of who does what, agents loop and burn budget,
recurring work is kicked off manually, and nobody approves risky actions.

## Solution
An original, working agent-management system — run your agents like a company:

- **Org chart** — hire agents, set roles, managers, models and skills
- **Goals** — company goals with progress, linked to tasks
- **Tasks** — kanban board (to do / doing / done), assigned to agents
- **Budgets** — per-agent monthly budget, spend tracking, auto-pause at the limit
- **Heartbeats** — run an agent: it completes its next task, charges its budget,
  or pauses and requests approval when money runs out
- **Approvals** — human approve/reject gate for budget and risky actions
- **Routines** — scheduled recurring work that creates tasks
- **Activity log** — full audit trail of everything that happened
- **Export / import** — your whole workspace as JSON

## Use it
Open the live link — it works immediately, data saved in your browser. No account.

## Run with backend (shared state + REST API)
```bash
python3 backend/server.py        # http://localhost:8787
curl localhost:8787/api/health
curl -X POST localhost:8787/api/heartbeat -d '{"agent":"a1"}'
```

## Test
```bash
python3 tests/test_server.py     # 3 tests: heartbeat, budget pause, unknown agent
```

Original code, MIT License. Inspired by the agent-orchestration category — not a copy of any existing project.
