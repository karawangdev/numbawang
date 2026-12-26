# NumbaWang (`nw`) Roadmap

Ultra-light **self-compiling** AI coding agent harness in pure **Wang** (`.wg`).
Target budget: **`< 60 KB`** stripped binary, instant startup, zero heavy runtimes.

## Milestone 1 — Core LLM Connection
- [x] Config provider via env (`NW_API_URL`, `NW_API_KEY` / `OPENAI_API_KEY`, `NW_MODEL`)
- [x] OpenAI-compatible `/v1/chat/completions` HTTP call via `curl` (OpenAI, OpenRouter, Groq, Ollama)
- [x] REPL slash commands: `/model <name>`, `/status`, `/clear`
- [x] Graceful dry-run fallback when no API key / endpoint is configured

## Milestone 2 — Agentic Tool Loop
- [ ] 4 core tools: `read_file`, `write_file`, `run_cmd`, `compile_wg_tool`
- [ ] Multi-step tool-calling loop with `max_steps` cap
- [ ] Safety confirmation `[y/N]` when `safe_mode=1`

## Milestone 3 — Proof-First & Token-Stingy Context
- [ ] Auto-run `nw prove` (`make test`) after edits and feed failures back to LLM
- [ ] Token-stingy outline context via `wangc outline --json`
- [ ] Session persistence (`.numbawang.session`)

## Milestone 4 — TUI Polish (Dogfooding in `wterm`)
- [ ] Streaming / spinner feedback while awaiting LLM
- [ ] Colored diff preview on file writes
- [ ] Arrow-key REPL history
