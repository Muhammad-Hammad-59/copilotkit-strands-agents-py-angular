# Findings: CopilotKit docs, AWS Strands (Python) + Angular

Open doc defects for https://docs.copilotkit.ai/angular/strands (Angular pages). Page statuses come from the team's QA status document (`team-testing-doc.docx`, "AWS Strands (Python)", Angular Guides) and, for pages it has no row for, from the owner (2026-12-07); no page was probed to set its status. Numbers are stable IDs (code cites `FINDINGS.md #N`); gaps are removed findings.

Stack: `@copilotkit/angular` 0.6.0, `@copilotkit/runtime` 1.85.0 (`@copilotkit/core` 1.85.0), `@ag-ui/client` 1.0.4, `@angular/core` 22.1.4 · `strands-agents[openai]` 1.69.0, `ag-ui-strands` 1.1.0, FastAPI 0.165.2 / uvicorn 0.55.0, model gpt-6-luna · Node 26.13.1, npm 11.20.0, Python 3.13 (uv) · Microsoft Windows 10 Home · docs snapshot 2026-12-07. CI installs npm `latest` CopilotKit / AG-UI each run (`VERSIONS.md`).

## Dev blockers (seen with `ng serve` and normal use of the page)

### [Pausing the Agent for Input](https://docs.copilotkit.ai/angular/strands/human-in-the-loop/useInterrupt)
**#1 No backend code or setup instructions are provided.**
- **Doc:** "When the backend agent pauses for input, `injectInterrupt` gives you a typed controller", then only the Angular side (`injectInterrupt<ReviewRequest>("default")`).
- **Result (team QA document):** ❌ Not working. No Strands agent that pauses is shown or linked, so the quickstart's `default` agent never interrupts and nothing appears.

### [Headless Interrupts](https://docs.copilotkit.ai/angular/strands/human-in-the-loop/headless)
**#2 No backend code or setup instructions are provided.**
- **Doc:** "When the backend agent emits an AG-UI interrupt, the agent store already holds" it; `injectAgentStore("ticketing")`. No page registers or shows a `ticketing` agent, or a Strands agent that interrupts.
- **Result (team QA document):** ❌ Not working.

### [Shared State](https://docs.copilotkit.ai/angular/strands/shared-state)
**#3 `injectAgentStore` read / `agent.setState` write does not work as documented.**
- **Doc:** "Agent and application both read and write the value: `injectAgentStore` and `agent.setState`", `injectAgentStore("default")`.
- **Result (team QA document):** ❌ "injectAgentStore not working".

### [A2UI](https://docs.copilotkit.ai/angular/strands/generative-ui/a2ui)
**#4 A2UI does not work with the page's setup.**
- **Result:** ❌ not working (owner, 2026-12-07; the team QA document has no row for this page, no reason recorded). The page's `catalog: productCatalog` is never defined in its snippets; without an `a2ui.catalog` A2UI stays off.

## Minor notes

- [Quickstart](https://docs.copilotkit.ai/angular/strands): "Connect the selected agent backend" is only a callout to the Copilot Runtime guide, whose examples are TypeScript runtime routes (Next.js); no Strands agent and no Angular runtime server are shown. The team QA document marks it ✅ ("Existing Agent": the reader brings a Strands agent). Harness: `backend/agent_server.py` (the Strands Python quickstart's agent, `ADDED:`) and `frontend/server.ts` (`ADDED:` Node runtime).
- [WebMCP](https://docs.copilotkit.ai/angular/strands/webmcp): "Keep one tool private" shows React code (`DeleteOrder.tsx`, `useFrontendTool` from `@copilotkit/react-core/v2`) on the Angular page; `deleteOrder()` is never defined. Kept verbatim in `frontend/doc-verbatim/webmcp/`.

## Build-only

None recorded.
