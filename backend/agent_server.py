# ADDED: the Strands agent server of this harness (port 8271; the docs use 8000).
# The Angular quickstart (docs.copilotkit.ai/angular/strands, "Connect the selected agent backend")
# shows no agent: it sends the reader to the Copilot Runtime guide, whose examples are TypeScript
# runtime routes. The team status document tests it as "Existing Agent": the reader brings a Strands
# agent. The agent below is the Strands (Python) quickstart's own main.py (docs.copilotkit.ai/strands,
# Python tab), mounted at /default instead of "/" so one server can also serve the Sub-agents page.
import os
import sys
from pathlib import Path

from ag_ui_strands import StrandsAgent, create_strands_app
from fastapi import FastAPI
from strands import Agent
from strands.models.openai import OpenAIModel

# Setup your Strands agent
api_key = os.getenv("OPENAI_API_KEY", "")
model = OpenAIModel(
    client_args={"api_key": api_key},
    model_id="gpt-6-luna",
)

agent = Agent(
    model=model,
    system_prompt="You are a helpful AI assistant.",
)

# Wrap with AG-UI integration
agui_agent = StrandsAgent(
    agent=agent,
    name="strands_agent",
)

# CHANGED: Sub-agents page. Its python excerpt is `src/agents/agent.py` of the CopilotKit showcase's
# Strands integration; showcase/ holds that package verbatim (agents/ + the shared tools/ it imports).
sys.path.insert(0, str(Path(__file__).parent / "showcase"))
from agents.agent import build_showcase_agent  # noqa: E402

app = FastAPI(title="Strands agent server")


@app.get("/health")  # CHANGED: readiness check for start-all.sh / CI
async def health() -> dict[str, str]:
    return {"status": "ok"}


app.mount("/default", create_strands_app(agui_agent, "/"))  # CHANGED: doc mounts it at "/"
try:
    app.mount("/subagents", create_strands_app(build_showcase_agent(), "/"))  # CHANGED: Sub-agents page agent
except RuntimeError as exc:  # HARNESS: the showcase agent refuses to start without OPENAI_API_KEY; keep /default and /health up (smoke runs keyless)
    print(f"/subagents not mounted: {exc}", flush=True)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8271")))  # CHANGED: doc port 8000
