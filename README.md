# Multi-Agent Incident Response

![screenshot](assets/screenshot.svg)

## Industry problem
Single AI agents hallucinate, loop forever and take irreversible actions without traceability, budgets or human approval.

## Solution
Planner, triage, researcher, writer and critic agents with tool budget, full trace, revision loop and a human approval gate before any action.

## Architecture
5 specialised agents + budget + trace + critic revision + human approval gate + API + live trace frontend.

## Run
```bash
python3 src/agents.py
python3 tests/test_agents.py
```

## Live app
GitHub Pages (enable Settings → Pages → Deploy from branch → main / root): https://umerhamodi.github.io/multi-agent-system/

## Research references
- https://useagentshield.net/blog/5-risks-ai-agents-production

Working tool: real inputs, browser-local save/history, JSON/CSV export, file import. Backend code included for server deployment. MIT License.

## Published industry research
- Anthropic: integration 46%, cost 43%, data 42% barriers
- Boomi: 61% data failures
- Frends: only 25.5% see real impact
- Freshworks: 25% complexity barrier

This project addresses these with runnable frontend+backend, tests and traceable output.
