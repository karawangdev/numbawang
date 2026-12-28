# NumbaWang (`nw`) Roadmap

Ultra-light **self-compiling** AI coding agent harness in pure **Wang** (`.wg`).
Current build: **`v0.0.5`** (`~408 KB` stripped ARM64 Mach-O, **100% pure Wang**, zero C shim, zero runtime dependencies).
Related: [AGENTS.md](../AGENTS.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DESIGN.md](DESIGN.md) · [KEYBOARD.md](KEYBOARD.md) · [STANDARDS.md](STANDARDS.md)

## Shipped in `v0.0.5`
### Core Harness & Provider Management
- [x] Persistent config (`~/.config/numbawang/config`) & named profiles (`/profiles`).
- [x] Interactive `/setup` wizard (Ollama, OpenAI, OpenRouter, Groq, GitHub Copilot OAuth, GitHub Models, Apple FM, Custom URL) with arrow/enter/click selection & fetched model filter.
- [x] On-device Apple Foundation Models (`/apple`), local token saver (`/assist` → `save:fm` / `save:ollama`), and local prompt refiner (`/refine`).
- [x] Ephemeral native `.wg` tools (`nw tool new`, `nw tool list`), `nw duel`, `nw update`, and `nw prove` (`★ THAT'S NUMBAWANG!` / `NOT NUMBAWANG`).

### Multi-Turn Agent & Sessions
- [x] Full `messages[]` history persisted in `~/.config/numbawang/sessions/<sid>.jsonl` with `nw resume <id>` & auto-copy on exit.
- [x] Per-PID session isolation (`~/.config/numbawang/.proc/<pid>`) with dead-PID pruning & hiding dead resume links.
- [x] 7-tool loop (`LIST_DIR`, `SEARCH`, `READ_FILE`, `OUTLINE`, `WRITE_FILE`, `EDIT_FILE`, `RUN_CMD`) with `wgrep`, `ls -1Ap`, undo snapshots (`/rewind`), inline `ask`-mode confirm, and `ask | auto-edit | yolo` modes (`Shift+Tab`).
- [x] 3-tier token saver, passive `memory.md` (`<= 600` bytes), lazy-loaded `SKILL.md`, smart `/compact`, `/stats`, `/find`, `/export`.

### TUI, Rendering & Interaction
- [x] Alternate screen buffer (`?1049h/l`), responsive live resize, Sanggabuana palette, full Markdown renderer (`H1–H6`, emphasis, lists, tables, blockquotes, syntax-highlighted code blocks).
- [x] Real SSE streaming (`curl -sSN`), `Ctrl+C` interrupt saving partial replies, timestamps, usage metadata, day dividers, and floating date pill.
- [x] Collapsible sessions sidebar (`≡`, `Ctrl+B`, `/sidebar`, active down to `62` cols) with focused `↑`/`↓`+`Enter`, direct click switch, `+` new, and `d` delete.
- [x] Dimmed chat backdrop (`#050908`) behind every centered modal, column-jump rendering (`\x1b[<col>G`), `Esc`-first closing, unified `↑`/`↓`+`Enter`+click list modals, name-first `/` palette ranking, and guaranteed cursor/mouse restoration.
- [x] Contextual Numberwang quit quotes (live binary KB), `/rotate`, `/numberwang`, rotating thinking labels, milestone pills, and special-date home badges.
- [x] `/settings` unified modal (3 official Karawang themes: `sanggabuana`, `pakisjaya`, `industrial` with live preview + `mode`, `effort`, `fm_assist`, `icons`, `sidebar`, `trace`, `timestamps`, `auto_prove`, `fun_mode`).
- [x] Pure-Wang tests (`tests/unit.wg` 40/40, `tests/smoke.sh`, `tests/e2e.wg`).
- [x] Registered in `karawangdev/krwg-tap`.

## Open Backlog (Next)
| Priority | Item | Notes |
|---|---|---|
| **P1** | Multi-line auto-expanding composer (`1 → 4` rows) | Needs careful resize/scroll-region visual QA. |
| **P1** | Headless one-shot & stdin pipe (`cat err.log \| nw "jelasin"`) | Currently stubbed; useful for shell pipelines. |
| **P2** | Auto-compact trigger when `ctx %` crosses threshold | Prompt or compact automatically before hitting context ceiling. |
| **P2** | Sidebar session rename action | Delete & create already work; inline rename still pending. |
| **P2** | Re-run & expand `tests/e2e.wg` | Fold the 35 live PTY assertions (backdrop, `Esc` mouse restore, sidebar focus, narrow `80×26`) into the repo test suite. |
| **P3** | Unified diff preview inside inline edit confirm | Show compact `+`/`-` snippet before approving edits in `ask` mode. |
| **P3** | Resize handling inside `/stats` & `/diff` loops | Match live `last_c`/`last_r` refresh used by `/` and `@` palettes. |
