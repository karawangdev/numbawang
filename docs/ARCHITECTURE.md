# NumbaWang (`nw`) Architecture

Quick map of modules, compiler/runtime contract, and persisted state.
Related: [AGENTS.md](../AGENTS.md) · [DESIGN.md](DESIGN.md) · [KEYBOARD.md](KEYBOARD.md) · [STANDARDS.md](STANDARDS.md)

## 1. Source Modules (bundled in order by `Makefile`)
`cat src/01..06_*.wg > /tmp/nw_bundle.wg && wangc build /tmp/nw_bundle.wg -o nw --strip`

| Module | Responsibility |
|---|---|
| `src/01_sessions.wg` | Config/session paths, per-PID `.proc/<pid>` isolation, dead-PID pruning, `theme_name()` / `th_recolor()` (Sanggabuana, Pakisjaya, Industrial), `clip_utf8_plain()`, `dim_backdrop_frame()` |
| `src/02_render.wg` | Inline Markdown, headings, lists, blockquotes, tables, syntax-highlighted code blocks, ANSI-safe word wrap |
| `src/03_agent.wg` | System prompts, `memory.md` loader, `SKILL.md` lazy loader, 3-tier token saver, `is this numberwang?` reflex, SSE streaming `llm_chat_raw()`, thinking spinner |
| `src/04_cli_config.wg` | `read_cfg`/`set_cfg`, `cmd_prove`, `cmd_doctor`, `cmd_init`, `cmd_setup` (arrow/enter/click + fetched model filter), `cmd_copilot_login`, `cmd_apple_setup`, `fm_*` local co-processor, 7-tool agent loop, `cmd_rewind`, `cmd_duel` |
| `src/05_modals.wg` | Home screen (with special-date badges), `cmd_palette` (name-first ranking), `cmd_at_palette`, `sidebar_w`/`draw_sidebar_sel`/`sidebar_focus_loop`, `replay_session_viewport_h`, `/profiles`, `/models`, `/sessions`, `/memory`, `/skills`, `/stats`, `/find`, `/diff`, `show_error_modal`, `show_info_modal`, confirm cards, inline tool confirm, folder trust |
| `src/06_main.wg` | `cmd_repl()` loop, mouse/sidebar dispatch, `/rotate`, `/numberwang`, milestone pills, contextual quit screen + live binary size, CLI entrypoint `main()` |

## 2. Contract with `karawangdev/wang` (`wangc`)
`nw` relies on these pure-Wang runtime builtins emitted by `wangc` (`bootstrap/wangc_mini.wg`):
- `wg_input_chat()` (`wg_input_ex(prompt, 1)`): raw composer input with `/` & `@` triggers, `Shift+Tab`, `Ctrl+B`, `Ctrl+C`, `PgUp`/`PgDn`, `←`/`→`, resize polling (`__RESIZE__`), SGR mouse click (`__CLICK__:<col>:<row>`) & wheel, UTF-8 editing, OSC/focus filtering, and trailing SGR fragment stripping.
- `wg_read_key()`: single-key modal/palette reader returning `__UP__`, `__DOWN__`, `__LEFT__`, `__RIGHT__`, `__ENTER__`, `__TAB__`, `__ESC__`, `__BS__`, `__CTRL_B__`, `__CTRL_C__`, `__PGUP__`, `__PGDN__`, `__CLICK__:<col>:<row>`, or 1-char text.
- `time_now_ts()`, `time_today()`, `time_yesterday()`, `time_ms()`: timestamps without shell subshells.
- `json_get()`, `json_get_path()`, `json_extract_list()`: SSE delta, `usage`, and `tool_calls` parsing.
- `strip_ansi()`, `fs_*()`, `proc_capture()`, `proc_system()`.

## 3. Persisted State & Cache Files
| Path | Purpose |
|---|---|
| `~/.config/numbawang/config` | Active provider, `api_url`, `model`, `models`, `api_key`, `mode`, `effort`, `fm_assist`, `icons`, `sidebar`, `trace`, `skills` |
| `~/.config/numbawang/current` | Fallback active session ID when no `.proc/<pid>` entry exists |
| `~/.config/numbawang/.proc/<pid>` | Per-process active session ID (via `$PPID`), pruned automatically when PID exits |
| `~/.config/numbawang/sessions/<sid>.jsonl` | Structured chat history (`role`, `content`, `ts`, `usage`, `via`) |
| `~/.config/numbawang/profiles/<name>` | Saved provider profiles |
| `~/.config/numbawang/trusted_dirs` | Remembered trusted project folders |
| `~/.config/numbawang/memory.md` | Compact auto-learned user preferences (`<= 600` bytes) |
| `~/.config/numbawang/tools/` | Compiled ephemeral native `.wg` micro-tools |
| `/tmp/nw_vp.{key,txt,dates,days}` | Viewport render cache keyed by `v20:<sid>:<chat_w>:<size>:<model>:<trace>:<h_off>:<icons>:<theme>:<timestamps>:<today>` |
| `/tmp/nw_last_code.txt` | Last rendered code block (for `/copy`) |
| `/tmp/nw_local_assist.cache` | Cached local saver backend (`fm` / `ollama` / `none`) |

## 4. Data & UI Flow
```mermaid
flowchart LR
    U[User Input / Mouse] --> R[cmd_repl in 06_main.wg]
    R -->|/| P[cmd_palette / cmd_at_palette]
    R -->|≡ / Ctrl+B| S[sidebar_focus_loop]
    R -->|chat| A[ask_llm in 03_agent.wg]
    A --> T0[0-tok reflex / local saver]
    A --> L[SSE curl stream + tool_calls]
    L --> G[7 tools + inline confirm]
    G --> J[sessions/<sid>.jsonl]
    J --> V[replay_session_viewport_h + /tmp/nw_vp.*]
    V --> M[Modals over dim_backdrop_frame]
```
