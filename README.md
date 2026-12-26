# NumbaWang (`nw`)

```text
    ██  ██     ▄██
  ██████████  ▄████    NumbaWang (nw)
    ██  ██      ██     166 KB of pure Wang — zero Node, zero Python, zero bloat.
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
| **Binary size** | **`166 KB`** | `ls -lh ~/.local/bin/nw` |
| **Startup time** | **`4 ms`** (`0.004s`) | `time nw version` |
| **Peak memory footprint** | **`~1.2 MB`** (`1,278,240` bytes) | `/usr/bin/time -l nw` |
| **Max RSS** | **`~4.3 MB`** (`4,554,752` bytes) | `/usr/bin/time -l nw` |
| **Source code** | **100% pure Wang** (`.wg`, 6 modules) | `wangc build --strip` |

---

## Flagship Features

- **Original GUI-grade TUI** — KarawangDev Sanggabuana palette (`Teal`, `Emerald`, `Jade`, `Gold`, `Obsidian`), centered `#1` landing screen, pinned `#1 NumbaWang` top bar with session ID & git branch, and synchronized flicker-free rendering.
- **Flat Pop-up Modals** — `/setup`, `/profiles`, `/sessions`, `/skills`, `/memory`, `/status`, `/help`, confirmation dialogs, and error dialogs follow [docs/DESIGN.md](docs/DESIGN.md).
- **Instant `/` Command Palette** — Press `/` to open a fixed-height pop-up anchored above the composer with live per-keystroke filtering (`read_key()`).
- **Number Roulette → Progressive Streaming** — While waiting for the LLM, the `#` badge spins through numbers with a live timer (`http_post_spin()`), stops on `#1`, and streams the formatted response smoothly.
- **Multi-language Syntax Highlighting & `/copy`** — Pure-Wang single-pass tokenizer (C/C++, Python, JS/TS, Rust, Go, Wang, Bash, YAML/TOML, SQL) inside solid rectangular code blocks with one-command clipboard copy (`/copy`).
- **Cached Trackpad Scrolling** — Built-in alternate-screen viewport scrolling (`PageUp`/`PageDown` & trackpad wheel) backed by a render cache so scrolling stays smooth without re-parsing JSONL.
- **Time-Travel `/rewind`** — Automatically saves a snapshot before every `EDIT_FILE` / `WRITE_FILE` in `~/.config/numbawang/undo/`. Type `/rewind` to restore the last modified file immediately.
- **`nw duel` (2-Model Showdown)** — Pit two models against each other on the same prompt, compare latency (`ms`) and estimated tokens (`~tok`), and crown the fastest **`#1 NUMBAWANG!`**.
- **Passive Auto-Learning Memory** — Naturally captures preference rules (`selalu ...`, `jangan ...`, `always ...`, `never ...`, `prefer ...`) into `~/.config/numbawang/memory.md` (≤ 600 bytes) with 0 extra API tokens. Manage via `/learn` and `/memory`.
- **`SKILL.md` Compatible** — Automatically discovers skills from `~/.config/numbawang/skills/`, `~/.gemini/skills/`, and `./.numbawang/skills/`. `krwg-tools` is pinned at `#1` and active by default.
- **Folder-based Multi-session Resume** — Sessions are saved in `~/.config/numbawang/sessions/` with memorable names (`<folder>`, `<folder>-2`, ...), so `nw resume <id>` works from any directory (including read-only paths).
- **Self-compiling Ephemeral Tools (`nw tool new`)** — Compile native Wang micro-tools on the fly with `wangc` instead of spawning throwaway Python/Node scripts.
- **One-Command Self-Update (`nw update`)** — Pull, build, run `make test`, install to `~/.local/bin/nw`, and re-sign on macOS ARM64.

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
| **List files** | `LIST_DIR: <dir>` | `fs_find_files()` (Wang native) | Auto |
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
git clone https://github.com/madnaen/numbawang.git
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
| `/` | Open live-filtering Command Palette |
| `/setup` | Configure provider, URL, profile name, API key, and models |
| `/profiles` | View, switch, edit (name/URL/key/models), or delete profiles |
| `/sessions` | View, switch, create, or delete saved conversations |
| `/skills` | Toggle `SKILL.md` skills (`krwg-tools` pinned at `#1`) |
| `/memory` | View, add, or clear auto-learned preferences |
| `/learn <rule>` | Save a preference rule to `memory.md` |
| `/rewind` | Undo the last `EDIT_FILE` / `WRITE_FILE` change |
| `/copy` | Copy the last code block to clipboard (`pbcopy`) |
| `/model [name]` | Show active/saved models or switch model |
| `/mode [m]` | Cycle or set `ask` / `auto-edit` / `yolo` (`Shift+Tab` also cycles) |
| `/effort [e]` | Cycle or set `low` / `medium` / `high` |
| `/compact` | Trim active session to the last 12 messages |
| `/status` | Open status modal (provider, model, mode, effort, session `~tok`, skills, URL) |
| `/help` | Open commands summary modal |
| `/quit` | Exit cleanly and print the big `#1` resume card (`Ctrl+C` works too) |

---

## Architecture

Source is cleanly split into 6 focused `.wg` modules assembled at build time by [Makefile](Makefile):

- `src/01_sessions.wg` — Session storage & folder slugs
- `src/02_render.wg` — Markdown inline, word-wrap, multi-language syntax tokenizer, code blocks
- `src/03_agent.wg` — `SKILL.md` lazy loader, `memory.md`, distillation, 0-token guard, `llm_chat_raw`
- `src/04_cli_config.wg` — Config, `/setup`, 7-tool loop, `/rewind`, `nw duel`, `nw prove`
- `src/05_modals.wg` — Home screen, `/profiles`, `/sessions`, `/skills`, `/memory`, `/palette`, viewport cache
- `src/06_main.wg` — REPL loop & CLI `main()` (`nw update`, `nw resume`, `nw duel`)

## Design System & Roadmap

- UI and modal standards: [docs/DESIGN.md](docs/DESIGN.md)
- Roadmap & architecture plan: [docs/ROADMAP.md](docs/ROADMAP.md)

## License

AGPL-3.0 (see [LICENSE](LICENSE) and [TRADEMARKS.md](TRADEMARKS.md))
