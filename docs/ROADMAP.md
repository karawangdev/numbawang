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
- [x] Persistent config file (`~/.config/numbawang/config`) storing `provider`, `api_url`, `model`, `max_steps`, `safe_mode`.
- [x] Interactive **`/setup`** wizard (OpenAI, OpenRouter, Groq, Ollama local, Custom URL).
- [x] Honest unconfigured state: show `unconfigured — run /setup` instead of guessing `gpt-4o-mini`.
- [x] Auto-detect running local **Ollama** (`http://localhost:11434/api/tags`) and list installed models.
- [x] **`/models`** command to fetch & list installed models from local Ollama.

## Phase 2 — Real Multi-Turn Conversation & Resumable Sessions
- [x] Send full `messages[]` array (`system` from `AGENTS.md`, `user`, `assistant`) to the LLM instead of single-shot prompts.
- [x] Store full structured conversation history in `.numbawang/session.jsonl` (auto-resumed across runs).
- [ ] **`nw --resume`** / **`/resume`** to continue previous conversations.
- [x] **`/sessions`** command to inspect saved session message count.
- [x] **`/compact`** command to trim session to the last 12 messages.

## Phase 3 — Autonomous Multi-Step Agent Loop
- [ ] Proper tool schema (`read_file`, `write_file`, `edit_file`, `run_cmd`, `search_files`, `compile_wg_tool`).
- [x] Multi-step `while step < max_steps` loop: LLM calls `RUN_CMD:` / `READ_FILE:` → `nw` executes → feeds output back to LLM → repeats until done.
- [ ] **Auto-prove loop:** automatically run `nw prove` (`make test`) after file edits; if it fails, feed error output back to the LLM.
- [ ] Unified diff preview (`+` emerald / `-` coral) before applying `write_file` / `edit_file`.
- [ ] Granular permission modes: `ask` (default `[y/N]`), `auto-edit` (auto-approve edits, ask commands), `yolo` (auto-approve all).

## Phase 4 — Context Engineering & Token Efficiency
- [ ] Project instruction file (`AGENTS.md` / `.numbawang/rules.md`) auto-loaded into system prompt.
- [ ] Repo map / outline injection using `wangc outline --json` + file tree summary.
- [ ] Token usage & estimated cost tracker in the bottom status bar.
- [ ] `.gitignore`-aware file search so the agent never reads `node_modules` or build artifacts.

## Critical ROI Matrix (Highest Return → Lowest Return)

| Priority | Item | Why it matters (Honest Critique) | Effort |
| :--- | :--- | :--- | :--- |
| **P0 (Critical)** | Real multi-turn `messages[]` + JSONL session resume | Without this, `nw` forgets everything after 1 prompt — not a real harness yet. | Medium |
| **P0 (Critical)** | Autonomous `max_steps` tool loop (`read_file`, `write_file`, `edit_file`, `run_cmd`) | Core value of a harness: read → edit → test → self-heal without human copy-paste. | High |
| **P1 (High)** | Auto-detect local Ollama & `/models` picker | Zero-cost daily dogfooding with local models, zero manual URL typing. | Low |
| **P1 (High)** | Auto-load `AGENTS.md` + `wangc outline --json` repo map | Cuts token usage and stops the LLM from hallucinating repo structure. | Low |
| **P1 (High)** | Auto-prove loop (`make test` after edits) | What makes `NumbaWang` genuinely distinct (*proof-first harness*). | Low |
| **P2 (Medium)** | Unified diff preview (`+`/`-`) before writes | Builds trust so users actually approve edits instead of blindly hitting `y`. | Medium |
| **P2 (Medium)** | Permission modes (`ask` / `auto-edit` / `yolo`) | Reduces prompt fatigue during multi-step runs. | Low |
| **P2 (Medium)** | `/compact` context summarizer | Keeps long sessions cheap and inside small local-LLM context windows. | Medium |
| **P3 (Low)** | Arrow-key REPL history & line editing | Nice UX comfort, but doesn't unlock new agent capabilities. | Medium |
| **P3 (Low)** | SSE streaming + spinner animation | Makes waiting feel faster, but non-blocking correctness comes first. | Medium |
| **P3 (Low)** | Slash-command autocomplete & `SIGWINCH` redraw | Polish for power users once core loop works reliably. | Low |
| **P4 (Last)** | Register `nw` in `karawangdev/krwg-tap` | Only worth shipping publicly once P0 + P1 are battle-tested. | Low |

## Phase 5 — TUI & REPL Polish (Dogfooding in `wterm`)
- [ ] Arrow-key (`↑`/`↓`) input history & line editing (cursor left/right, backspace, Home/End).
- [ ] Streaming token output (`SSE` / `curl -N`) with live spinner animation.
- [ ] Slash-command autocomplete preview (`/h` → `/help`, `/m` → `/models`).
- [ ] Proper terminal resize redraw (`SIGWINCH` handling).
- [ ] Register `nw` in `karawangdev/krwg-tap` (`kw install nw`).
