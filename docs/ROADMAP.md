# NumbaWang (`nw`) Roadmap

Ultra-light **self-compiling** AI coding agent harness in pure **Wang** (`.wg`).
Target budget: **`< 60 KB`** stripped binary, instant startup, zero heavy runtimes.

## Milestone 1 — Core LLM Connection
- [x] Config provider via env (`NW_API_URL`, `NW_API_KEY` / `OPENAI_API_KEY`, `NW_MODEL`)
- [x] OpenAI-compatible `/v1/chat/completions` HTTP call via `curl` (OpenAI, OpenRouter, Groq, Ollama)
- [x] REPL slash commands: `/model <name>`, `/status`, `/clear`
- [x] Graceful dry-run fallback when no API key / endpoint is configured

## Milestone 2 — Agentic Tool Loop
- [x] Core tool primitives: `/read`, `/run`, `compile_wg_tool` (`nw tool new`)
- [x] Safety confirmation `[y/N]` before `/run`
- [x] LLM tool-call dispatch (`RUN_CMD:`, `READ_FILE:`) with `[y/N]` safety gate

## Milestone 3 — Proof-First & Token-Stingy Context
- [x] Proof-first runner (`nw prove` / `/prove`) printing `NUMBAWANG!`
- [x] Token-stingy outline context via `/outline <file.wg>` (`wangc outline --json`)
- [x] Session persistence (`.numbawang.session`)

## Milestone 4 — TUI Polish (Dogfooding in `wterm`)
- [x] Colored emerald/amber status & prompt UI in `nw` REPL
- [x] Thinking status indicator while awaiting LLM response
- [ ] Arrow-key REPL history (next)
