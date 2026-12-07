# Backend: AWS Strands (Python) over AG-UI

The agent server of the harness: `agent_server.py` (FastAPI) serves one AG-UI endpoint per agent with
`ag_ui_strands.create_strands_app`, on port 8271 (the docs use 8000).

| Path | What |
|---|---|
| `agent_server.py` | `/default`: the Strands (Python) quickstart's agent (`OpenAIModel` gpt-6-luna, `StrandsAgent`), `ADDED:` because the Angular quickstart shows none. `/subagents`: the Sub-agents page's agent. `GET /health` for `start-all.sh` and CI. |
| `showcase/agents/`, `showcase/tools/` | The CopilotKit showcase's Strands agents (`integrations/strands/src/agents`) and shared Python tools, verbatim. The Sub-agents page's `src/agents/agent.py` snippet is an excerpt of `agents/agent.py`; `build_showcase_agent()` serves it. |

## Run

```bash
cp .env.example .env      # set OPENAI_API_KEY
uv sync
uv run --env-file .env python agent_server.py
```

`bash ../start-all.sh` starts it together with the runtime and the Angular apps.
