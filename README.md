# Multi-Agent System

Planner → Researcher → Writer → Critic agent pipeline with shared memory, tool registry, retry loop, and full trace output. Runs offline with deterministic demo agents; LLM provider is pluggable.

![Project screenshot](assets/screenshot.svg)

## Architecture
Orchestrator coordinates specialised agents over shared memory. Critic scores the draft and triggers one revision pass when quality is below threshold. Every step is traced.

## Run
```bash
python3 -m src.demo "AI automation for small businesses"
```

## Test
```bash
python3 -m unittest discover -s tests -v
```

## What this demonstrates
- Production-style structure, validation and error handling
- Automated tests with no paid service required for the demo
- Clear configuration through environment variables where applicable
- Honest scope: demo data is labelled and no fake customers or metrics are claimed

Built by Muhammad Umer Mubarik.
