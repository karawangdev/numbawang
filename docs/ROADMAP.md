# NumbaWang (`nw`) Roadmap

Ultra-light **self-compiling** AI coding agent harness in pure **Wang** (`.wg`).
Target budget: **`< 60 KB`** stripped binary, instant startup (`< 5 ms`), zero heavy runtimes.

## Current Status (`v0.0.5`, `34 KB` stripped, `79.9%` Wang)
- [x] Interactive TUI/REPL with alternate screen buffer (`CSI ?1049h/l`), centered `#1` Sanggabuana logo, full-width framed input box, and status bar.
- [x] Ephemeral native tools (`nw tool new <name>`, `nw tool list`) compiled via `wangc build` into `~/.config/numbawang/tools/`.
- [x] Proof-first runner (`nw prove [cmd]`) printing `NUMBAWANG!` on exit 0.
- [x] Token-stingy symbol outline (`/outline <file.wg>` via `wangc outline --json`).
- [x] Basic OpenAI-compatible HTTP client via `curl` (`NW_API_URL`, `NW_API_KEY`, `NW_MODEL`).
- [x] Single-step tool dispatch (`RUN_CMD:`, `READ_FILE:`) with `[y/N]` safety gate.

---

## Phase 1 — Proper Provider & Model Management (Priority #1)
Remove hardcoded `gpt-4o-mini` fallback and make switching providers effortless.
- [ ] Persistent config file (`~/.config/numbawang/config`) storing `provider`, `api_url`, `model`, `max_steps`, `safe_mode`.
- [ ] Interactive **`/login`** / **`/setup`** wizard (choose: OpenAI, OpenRouter, Groq, Anthropic-compat, Gemini, Ollama local, Custom URL).
- [ ] Auto-detect running local **Ollama** (`http://localhost:11434/api/tags`) and list installed models.
- [ ] **`/models`** command to fetch & pick available models from the active provider API.
- [ ] Honest unconfigured state: show `no model configured — run /setup` instead of guessing `gpt-4o-mini`.

## Phase 2 — Real Multi-Turn Conversation & Resumable Sessions
- [ ] Send full `messages[]` array (`system`, `user`, `assistant`, `tool`) to the LLM instead of single-shot prompts.
- [ ] Store full structured conversation history in `.numbawang/sessions/<id>.jsonl` (JSONL per session).
- [ ] **`nw --resume`** / **`/resume`** to continue previous conversations.
- [ ] **`/sessions`** to list, rename, or delete saved sessions.
- [ ] **`/compact`** command to summarize older messages when context grows large.

## Phase 3 — Autonomous Multi-Step Agent Loop
- [ ] Proper tool schema (`read_file`, `write_file`, `edit_file`, `run_cmd`, `search_files`, `compile_wg_tool`).
- [ ] Full `while step < max_steps` loop: LLM calls tool → `nw` executes → feeds output back to LLM → repeats until done.
- [ ] **Auto-prove loop:** automatically run `nw prove` (`make test`) after file edits; if it fails, feed error output back to the LLM.
- [ ] Unified diff preview (`+` emerald / `-` coral) before applying `write_file` / `edit_file`.
- [ ] Granular permission modes: `ask` (default `[y/N]`), `auto-edit` (auto-approve edits, ask commands), `yolo` (auto-approve all).

## Phase 4 — Context Engineering & Token Efficiency
- [ ] Project instruction file (`AGENTS.md` / `.numbawang/rules.md`) auto-loaded into system prompt.
- [ ] Repo map / outline injection using `wangc outline --json` + file tree summary.
- [ ] Token usage & estimated cost tracker in the bottom status bar.
- [ ] `.gitignore`-aware file search so the agent never reads `node_modules` or build artifacts.

## Phase 5 — TUI & REPL Polish (Dogfooding in `wterm`)
- [ ] Arrow-key (`↑`/`↓`) input history & line editing (cursor left/right, backspace, Home/End).
- [ ] Streaming token output (`SSE` / `curl -N`) with live spinner animation.
- [ ] Slash-command autocomplete preview (`/h` → `/help`, `/m` → `/models`).
- [ ] Proper terminal resize redraw (`SIGWINCH` handling).
- [ ] Register `nw` in `karawangdev/krwg-tap` (`kw install nw`).
