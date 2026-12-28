# NumbaWang (`nw`)

```text
    ██  ██     ▄██
  ██████████  ▄████    NumbaWang (nw)
    ██  ██      ██     ~408 KB of pure Wang — zero Node, zero Python, zero bloat.
  ██████████    ██     "That's NumbaWang!"
    ██  ██    ██████
```

**Ultra-light, self-compiling AI coding agent harness written in 100% pure [Wang](https://github.com/karawangdev/wang).**

[Quick Start](#quick-start) · [Benchmarks](#benchmarks) · [Flagship Features](#flagship-features) · [Token-Saving Strategy](#token-saving-strategy) · [Tools](#coding-agent-tools) · [Commands](#commands)

---

## Benchmarks

Measured locally on **macOS ARM64** (single stripped binary, zero C shim, zero runtime dependencies):

| Metric | Value | How Measured |
| :--- | :--- | :--- |
| **Binary size** | **`~408 KB`** | `ls -lh ~/.local/bin/nw` |
| **E2E suite (`tests/e2e.wg`)** | **`6.55 MB` max RSS** | pure Wang (`−61%` vs Python harness) |
| **Source code** | **100% pure Wang** (`.wg`, 6 modules) | `wangc build --strip` |

---

## Flagship Features

- **Original GUI-grade TUI** — KarawangDev Sanggabuana palette (`Teal`, `Emerald`, `Jade`, `Gold`, `Obsidian`), centered `#1` landing screen, pinned `#1 NumbaWang` top bar with session ID & git branch, responsive live resize, and synchronized flicker-free rendering.
- **Full Markdown Renderer (`src/02_render.wg`)** — Headings (`H1–H6`), bold/italic/strikethrough/inline code, links & images, nested bullets, task lists, ordered lists, blockquotes, horizontal rules, aligned box-drawn tables, and multi-language syntax-highlighted code blocks with horizontal scroll & `/copy`.
- **Real SSE Token Streaming** — Progressive token-by-token streaming (`curl -sSN`) with `Ctrl+C` interrupt (saves partial text), automatic plain-JSON fallback, structured `tool_calls` JSON adapter, and live `usage` extraction via native `json_get_path()`.
- **Timestamps, Token Usage & WhatsApp-style Date Pill** — Native `time_now_ts()` / `time_today()` / `time_yesterday()` metadata (zero `date` subshells), inline day dividers (`Hari ini`, `Kemarin`, `25 Des 2026`), and a floating date pill centered at row 2 while scrolling multi-day sessions.
- **3-Tier Token Saver + Local Apple FM / Ollama** — Clickable `save` footer pill (`save:off`, `save:fm`, `save:ollama`, `save:none`). Instant `0 tok` multi-word reflex → on-device casual chat routing (`0 cloud tok`) → adaptive compact cloud system prompt (`−88%` prompt size).
- **Instant `/` & `@` Popups** — Press `/` for live-filtering commands (name matches ranked ahead of descriptions, `↑`/`↓` + mouse wheel + `Enter`/`Tab`, auto-clamps on zoom/resize, restores mouse tracking on exit), or `@` (at start / after space) for live-filtering `@file` and `@skill` context attachment.
- **Collapsible Sessions Sidebar (`≡` / `Ctrl+B` / `/sidebar`)** — Click the top-left `≡` hamburger or press `Ctrl+B` to open focused (`↑`/`↓`+`Enter`, `n` new, `d` delete, click to switch, `Esc`/`Tab` back to composer). Works down to `62` cols (`20` col narrow, `24` col wide); each running `nw` instance stays isolated via `.proc/<pid>`.
- **Dimmed Modal Backdrops & Unified `Esc`-First UX** — All centered modals (`/setup`, `/profiles`, `/models`, `/sessions`, `/stats`, `/find`, `/diff`, `/memory`, `/skills`, `Ctrl+C` exit confirm, folder trust, errors) float over softly dimmed chat history with zero left-side artifacts, `↑`/`↓`+`Enter`+click selection, hidden cursor, and instant single-key `Esc` close. Tool permissions prompt inline right beneath the tool badge.
- **Playful Numberwang Touches (0 tok)** — Contextual quit quotes (live binary KB, saved tokens, late-night check), `/rotate` board-spin animation, `/numberwang` (`/spin`) verdict, `nw prove` quiz badges (`★ THAT'S NUMBAWANG!` / `NOT NUMBAWANG`), rotating thinking labels, milestone pills, and special-date home badges.
- **Opt-in Icon Layer (`/icons`)** — Zero-bloat `unicode` (default) or `nerd` icon mode for code copy badges, tool badges, and the `save` pill.
- **Pure-Wang E2E Test Suite (`tests/e2e.wg`)** — Automated PTY tests verifying modals, paste collapse, session replay, and hygiene guards (`0` `python3` calls, `0` raw linear prompts).
- **Passive Auto-Learning Memory & `SKILL.md`** — Captures preference rules into `~/.config/numbawang/memory.md` (≤ 600 bytes) and lazy-loads `SKILL.md` skills (`krwg-tools` pinned at `#1`).
- **Folder-based Multi-session Resume** — Memorable session IDs (`<folder>`, `<folder>-2`, ...) with auto-copied `nw resume <id>` on exit.
- **Self-compiling Tools & Self-Update** — `nw tool new`, `nw prove`, `nw duel`, and `nw update` (pull, build, test, install, ad-hoc codesign).

---

## Token-Saving Strategy

NumbaWang applies **10 layers** of token discipline to keep costs flat across long sessions:

| Layer | How It Saves Tokens |
| :--- | :--- |
| **1. Minimal system prompt** | ~120 tokens total instead of multi-kilobyte boilerplate per turn |
| **2. Lazy-load `SKILL.md`** | Sends only each active skill's 1-line `description:` instead of full file contents |
| **3. Compact `memory.md`** | Caps learned user preferences at ≤ 600 bytes (~120 tokens) so rules are never re-explained |
| **4. Effort-aware rolling window** | `low`: 6 msgs / 4 steps · `medium`: 10 msgs / 8 steps · `high`: 20 msgs / 16 steps |
| **5. Tool output distillation** | Active turn sees full output; `session.jsonl` keeps only a 1-line distilled summary for future turns |
| **6. AST skeleton first** | Large `.wg` files (> 4 KB) return `wangc outline --json` instead of truncated raw code |
| **7. Diff-only memory** | `WRITE_FILE` records status + byte count instead of duplicating the entire file into chat history |
| **8. Hybrid 0-token guard** | Local commands (`git status`, `git diff`, `make test`, `list files`) & short multi-language acks/greetings/vents respond locally (`0 tok`) |
| **9. Fence-tolerant parser** | Strips wrapping code fences around tool calls so smaller models succeed without wasteful retries |
| **10. Native Wang tools + `~tok`** | Uses `wgrep` (34 KB) & `wangc outline --json`, plus live `~tok` estimate in `/status` and `/compact` |

---

## Coding Agent Tools

| Tool | Protocol | Backend | Permission Gate |
| :--- | :--- | :--- | :--- |
| **List files** | `LIST_DIR: <dir>` | `ls -1Ap` (sorted, skips `.DS_Store`, no LLM distillation) | Auto |
| **Search code** | `SEARCH: <pattern>` | `wgrep` (34 KB Wang native, fallback `grep -rn`) | Auto |
| **Read file** | `READ_FILE: <path>` | `fs_read()` / `wangc outline --json` (> 4 KB `.wg`) | Auto |
| **AST outline** | `OUTLINE: <path>` | `wangc outline --json` (Wang native) | Auto |
| **Write file** | `WRITE_FILE: <path>` | `fs_write()` + undo snapshot | `ask` confirms; `auto-edit`/`yolo` auto |
| **Edit file** | `EDIT_FILE: <path>` | `str_replace()` + diff preview + undo snapshot | `ask` confirms; `auto-edit`/`yolo` auto |
| **Run shell** | `RUN_CMD: <cmd>` | `proc_capture()` (Wang builtin) | `yolo` auto; otherwise confirms |

---

## Quick Start

### Build from source (requires `wangc`)

```bash
git clone https://github.com/karawangdev/numbawang.git
cd numbawang
make test
cp -f nw ~/.local/bin/nw
codesign --force --sign - ~/.local/bin/nw   # macOS ARM64
```

### CLI Usage

```bash
nw                                    # Start a new interactive session
nw resume <id>                        # Resume a saved session with full history replay
nw duel "<prompt>" [modelA] [modelB]  # Pit 2 models head-to-head
nw update                             # Pull, build, test, install, and codesign
nw doctor                             # Check wangc, API key, and config
nw tool new <name>                    # Scaffold & compile a native .wg micro-tool
nw tool list                          # List compiled micro-tools
nw prove [cmd]                        # Proof-first runner (default: make test)
```

---

## Commands

| Command | Description |
| :--- | :--- |
| `/` | Open live-filtering Command Palette (`↑`/`↓` + mouse wheel + `Enter`/`Tab`) |
| `Ctrl+B` / `/sidebar` | Toggle left sessions sidebar (`≡`) |
| `@` | Open live-filtering `@file` & `@skill` context popup |
| `/stats` | Token usage, savings & `0 tok` / local / cloud breakdown (`a` all sessions) |
| `/find [query]` | Search messages & jump straight to date (activates floating date pill) |
| `/export [file.md]` | Export active session to Markdown (copies path to clipboard) |
| `/diff` | Open colored `git diff` modal (`j`/`k` or `↑`/`↓` scroll, `r` rewind) |
| `/settings` | Unified modal: Karawang themes (`sanggabuana`/`pakisjaya`/`industrial`), `mode`, `effort`, `save`, `icons`, `sidebar`, `trace`, `timestamps`, `auto_prove`, `fun_mode` |
| `/setup` | Configure provider, URL, profile name, API key, and models |
| `/apple` | Set up on-device Apple Foundation Models (`fm serve`) |
| `/copilot` | GitHub Copilot OAuth login |
| `/assist` | Toggle local token saver (`save:fm` / `save:ollama`) |
| `/refine <prompt>` | Rewrite prompt concisely locally (`pbcopy`) |
| `/icons` | Toggle `unicode` / `nerd` icon set |
| `/trace` | Toggle expand/collapse tool call traces |
| `/profiles` | View, switch, edit (name/URL/key/models), or delete profiles |
| `/models` | Pick or switch active provider models |
| `/sessions` | View, switch, create, or delete saved conversations |
| `/skills` | Toggle `SKILL.md` skills (`krwg-tools` pinned at `#1`) |
| `/memory` | View, add, or clear auto-learned preferences |
| `/learn <rule>` | Save a preference rule to `memory.md` |
| `/rewind` | Undo the last `EDIT_FILE` / `WRITE_FILE` change |
| `/copy` | Copy the last code block to clipboard (`pbcopy`) |
| `/model [name]` | Show active/saved models or switch model |
| `/mode [m]` | Cycle or set `ask` / `auto-edit` / `yolo` (`Shift+Tab` also cycles) |
| `/effort [e]` | Cycle or set `low` / `medium` / `high` |
| `/compact` | Compact session (AI summary when `save` is on) |
| `/status` | Open status modal (usage, saved tok, icons, session, URL) |
| `/rotate` | Rotate the board animation & clear viewport cache (`0 tok`) |
| `/numberwang` | Spin a random Numberwang verdict (`0 tok`, alias `/spin`) |
| `/help` | Open commands summary modal |
| `/quit` | Exit cleanly and copy `nw resume <id>` (double `Ctrl+C` confirm) |

---

## Architecture

Source is cleanly split into 6 focused `.wg` modules assembled at build time by [Makefile](Makefile):

- `src/01_sessions.wg` — Session storage & folder slugs
- `src/02_render.wg` — Markdown inline, word-wrap, multi-language syntax tokenizer, code blocks
- `src/03_agent.wg` — `SKILL.md` lazy loader, `memory.md`, distillation, 0-token guard, `llm_chat_raw`
- `src/04_cli_config.wg` — Config, `/setup`, 7-tool loop, `/rewind`, `nw duel`, `nw prove`
- `src/05_modals.wg` — Home screen, `/profiles`, `/sessions`, `/skills`, `/memory`, `/palette`, viewport cache
- `src/06_main.wg` — REPL loop & CLI `main()` (`nw update`, `nw resume`, `nw duel`)

## Documentation & Standards

- Agent entry point (read first): [AGENTS.md](AGENTS.md)
- Architecture, module & state map: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- Visual design & colors: [docs/DESIGN.md](docs/DESIGN.md)
- Keyboard & mouse standards (`Esc`-first): [docs/KEYBOARD.md](docs/KEYBOARD.md)
- Engineering, backdrop & QA standards: [docs/STANDARDS.md](docs/STANDARDS.md)
- Roadmap & open backlog: [docs/ROADMAP.md](docs/ROADMAP.md)

## License

AGPL-3.0 (see [LICENSE](LICENSE) and [TRADEMARKS.md](TRADEMARKS.md))
