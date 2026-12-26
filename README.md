<div align="center">

```text
    ██  ██     ▄██
  ██████████  ▄████    NumbaWang (nw)
    ██  ██      ██     149 KB of pure Wang — zero Node, zero Python, zero bloat.
  ██████████    ██     "That's NumbaWang!"
    ██  ██    ██████
```

**Ultra-light, self-compiling AI coding agent harness written in 100% pure [Wang](https://github.com/karawangdev/wang).**

[Quick Start](#quick-start) · [Benchmarks](#benchmarks) · [Features](#features) · [Tools](#coding-agent-tools) · [Commands](#commands)

</div>

---

## Benchmarks

Measured locally on **macOS ARM64** (stripped single binary, zero C shim, zero runtime dependencies):

| Metric | Value | How Measured |
| :--- | :--- | :--- |
| **Binary size** | **`149 KB`** | `ls -lh ~/.local/bin/nw` |
| **Startup time** | **`4 ms`** (`0.004s`) | `time nw version` |
| **Peak memory footprint** | **`~1.2 MB`** (`1,278,240` bytes) | `/usr/bin/time -l nw` |
| **Max RSS** | **`~4.3 MB`** (`4,554,752` bytes) | `/usr/bin/time -l nw` |
| **Language** | **100% pure Wang** (`.wg`) | Built directly with `wangc build --strip` |

Runs smoothly on older laptops, small VPS instances, SSH sessions, and mobile terminals.

---

## Features

- **Original GUI-grade TUI** — KarawangDev Sanggabuana palette (`Teal`, `Emerald`, `Jade`, `Gold`, `Obsidian`), centered `#1` landing screen, pinned `#1 NumbaWang` top bar with session ID & git branch, and synchronized flicker-free rendering.
- **Flat Pop-up Modals** — `/setup`, `/profiles`, `/sessions`, `/skills`, `/status`, `/help`, confirmation dialogs, and error dialogs follow [docs/DESIGN.md](docs/DESIGN.md).
- **Instant `/` Command Palette** — Press `/` to open an anchored pop-up directly above the composer with live per-keystroke filtering (`read_key()`).
- **Number Roulette → Progressive Streaming** — While waiting for the LLM response, the `#` badge spins through numbers with a live timer (`http_post_spin()`), lands on `#1`, and streams the formatted response smoothly.
- **Multi-language Syntax Highlighting & `/copy`** — Pure-Wang single-pass tokenizer (C/C++, Python, JS/TS, Rust, Go, Wang, Bash, YAML/TOML, SQL) inside solid rectangular code blocks with one-command clipboard copy (`/copy`).
- **Multi-provider Profiles & Multi-model** — Save multiple accounts/keys under custom profile names (`~/.config/numbawang/profiles/`), auto-fetch `/models`, switch providers while preserving `mode` and `effort`.
- **Folder-based Multi-session Resume** — Sessions are saved in `~/.config/numbawang/sessions/` with memorable names (`<folder>`, `<folder>-2`, ...), so `nw resume <id>` works from any directory (including read-only paths).
- **`SKILL.md` Compatible** — Automatically discovers skills from `~/.config/numbawang/skills/`, `~/.gemini/skills/`, and `./.numbawang/skills/`. `krwg-tools` is pinned first and active by default.
- **Self-compiling Ephemeral Tools (`nw tool new`)** — Compile native Wang micro-tools on the fly with `wangc` instead of spawning throwaway Python/Node scripts.
- **Proof-first Workflow (`nw prove`)** — Verify builds and tests before claiming a task is done.

---

## Coding Agent Tools

| Tool | Protocol | Backend | Permission Gate |
| :--- | :--- | :--- | :--- |
| **List files** | `LIST_DIR: <dir>` | `fs_find_files()` (Wang native) | Auto |
| **Search code** | `SEARCH: <pattern>` | `wgrep` (34 KB Wang native, fallback `grep -rn`) | Auto |
| **Read file** | `READ_FILE: <path>` | `fs_read()` (Wang native, 4 KB cap) | Auto |
| **AST outline** | `OUTLINE: <path>` | `wangc outline --json` (Wang native) | Auto |
| **Write file** | `WRITE_FILE: <path>` | `fs_write()` (Wang native) | `ask` confirms; `auto-edit`/`yolo` auto |
| **Edit file** | `EDIT_FILE: <path>` | `str_replace()` + `-`/`+` diff preview | `ask` confirms; `auto-edit`/`yolo` auto |
| **Run shell** | `RUN_CMD: <cmd>` | `proc_capture()` (Wang builtin) | `yolo` auto; otherwise confirms |

---

## Quick Start

### Build from source (requires `wangc`)

```bash
git clone https://github.com/madnaen/numbawang.git
cd numbawang
make test
cp nw ~/.local/bin/nw
codesign --force --sign - ~/.local/bin/nw   # macOS ARM64
```

### Run

```bash
nw                  # Start a new interactive session
nw resume <id>      # Resume a saved session with full history replay
nw doctor           # Check wangc, API key, and config
nw tool new <name>  # Scaffold & compile a native .wg micro-tool
nw tool list        # List compiled micro-tools
nw prove [cmd]      # Proof-first runner (default: make test)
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
| `/copy` | Copy the last code block to clipboard (`pbcopy`) |
| `/model [name]` | Show active/saved models or switch model |
| `/mode [m]` | Cycle or set `ask` / `auto-edit` / `yolo` (`Shift+Tab` also cycles) |
| `/effort [e]` | Cycle or set `low` / `medium` / `high` |
| `/compact` | Trim active session to the last 12 messages |
| `/status` | Open status modal (provider, model, mode, effort, session, URL) |
| `/help` | Open commands summary modal |
| `/quit` | Exit cleanly and print the styled `#1` resume card (`Ctrl+C` works too) |

---

## Design System & Roadmap

- UI and modal standards: [docs/DESIGN.md](docs/DESIGN.md)
- Roadmap & architecture plan: [docs/ROADMAP.md](docs/ROADMAP.md)

## License

AGPL-3.0 (see [LICENSE](LICENSE) and [TRADEMARKS.md](TRADEMARKS.md))
