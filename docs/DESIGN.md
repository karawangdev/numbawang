# NumbaWang (`nw`) Design System

Single source of truth for all `nw` terminal UI screens, modals, Markdown rendering, and runtime rules.
All UI and E2E tests stay **100% pure Wang** (zero C shim, zero Python runtime dependencies; stripped binary `~246 KB`).

## 1. Color Palette (KarawangDev Sanggabuana)
- **Teal (Logo top / `#` / composer accent / H1):** `#2DD4BF` (`38;2;45;212;191`)
- **Emerald (Active state / primary / H2 / list markers):** `#34D399` (`38;2;52;211;153`)
- **Jade (Secondary bar):** `#10B981` (`38;2;16;185;129`)
- **Forest (Logo shadow):** `#059669` (`38;2;5;150;105`)
- **Gold (`1` / provider / highlights / italic):** `#FBBF24` (`38;2;251;191;36`)
- **Error:** `#F87171` (`38;2;248;113;113`)
- **Text primary:** `#E6F2EC` (`38;2;230;242;236`)
- **Text muted:** `#64748B` / `#94A3B8`
- **Top bar bg:** `#0A100E` (`48;2;10;16;14`)
- **Card / Modal body bg:** `#0C1412` (`48;2;12;20;18`)
- **Elevated composer bg:** `#14201D` (`48;2;20;32;29`)
- **Modal header bg:** `#14241F` (`48;2;20;36;31`)
- **Modal footer bg:** `#101A17` (`48;2;16;26;23`)

## 2. Layout Architecture
- **Alternate screen buffer:** Always enter with `CSI ?1049h` and exit cleanly with `CSI ?1049l`.
- **Responsive terminal sizing:** Refresh both `cols` (`TIOCGWINSZ`) and `rows` (`stty size < /dev/tty`) live on every loop iteration. `input_chat()` polls `TIOCGWINSZ` via `select()` (100ms idle) and returns `__RESIZE__` so resizing automatically clears, resets scroll region, and re-wraps all messages, tables, composer, and footer pills without requiring a keypress.
- **Pinned top bar (row 1):**
  - Left: `≡  #1 NumbaWang` (clickable hamburger `≡` toggles left sessions sidebar; teal `#`, gold `1`, bold `NumbaWang`).
  - Right: `● <provider> · <session_id> · <git_branch> [· ctx P%]  v0.0.5` (green dot when configured, red when `none`).
- **Collapsible sessions sidebar (`≡` / `/sidebar`, auto-hides `< 90` cols):**
  - Fixed `24`-col left panel (`#0C1412`, `│` border at col 25) listing newest sessions (`●` emerald active row, click to switch instantly, `+` for new session, `≡ hide`).
  - When open, chat viewport, floating date pill, composer card, and footer pills shift cleanly to `col 26 .. cols` using `\x1b[K` so the sidebar never flickers.
- **Centered home screen:**
  1. Announcement badge above logo.
  2. `#1` Sanggabuana logo + `NumbaWang · "That's NumbaWang!"`.
  3. Flat borderless `#0C1412` composer card.
  4. Colored pill badges below the card: ` provider `  ` model `  ` mode `  ` effort ` (all clickable).
  5. Quiet starter hints row below pills.
- **Chat mode:**
  - Bottom-pinned elevated `#14201D` composer card spanning `cols - 4` with left teal accent bar `▌`.
  - 1-line breathing gap between scroll region (`2 .. rows-6`) and composer card.
  - Right-aligned ` you ` bubbles for user prompts (with muted `HH:MM` timestamp on the left when present); flush-left `#1 <provider> · <model> · <effort> · <HH:MM> · ↑<in> ↓<out> tok` header for assistant turns (fallback `~<n> tok` when provider omits `usage`).
  - Inline centered day dividers (`────  Hari ini  ────`, `Kemarin`, `25 Des 2026`) whenever message date changes; WhatsApp-style floating date pill centered at row 2 when scrolling (`scroll_off > 0`) on multi-day or older sessions.
  - Inline flush-left thinking spinner with live timer and `Ctrl+C to interrupt`.
  - Collapsible tool traces (`▸ N steps (...) · /trace to expand`).

## 3. Markdown Rendering (`src/02_render.wg`)
- **Headings (`#`..`######`):** Strip `#` markers; distinct hierarchy (`H1` bold underline teal, `H2` bold emerald, `H3` bold bright, `H4–H6` bold slate); wrap-safe.
- **Emphasis:** `**bold**` / `__bold__`, `*italic*` / `_italic_` (boundary-aware so `snake_case` is untouched), `~~strikethrough~~`, `` `inline code` `` pill (`#12201D` bg, teal text).
- **Links & Images:** `[label](url)` underlined teal (+ dim URL when short & non-`file://`); `![alt](url)` → `[img: alt]`.
- **Lists:** Nested bullets (`•`, `◦`, `▪`), task lists (`[ ]`, `[✓]`), ordered lists (`1.`, `2.`, `10.` bold emerald) — all with aligned hanging indents.
- **Blocks:** Fenced code blocks (language header, `/copy`, syntax highlight, horizontal scroll `‹`/`›`), tables (`┌─┬─┐` box borders, `:---`/`:---:`/`---:` alignment, auto column shrink + `…`), blockquotes (`▎` emerald bar, nested `>>`), horizontal rules (`────`).
- **Wrap-safe ANSI:** Render inline markdown before `wrap_ansi()` so SGR styles reopen cleanly across line breaks without leaking raw `**` or counting escape bytes.

## 4. Pop-up Modals (Strict Hygiene Rules)
Applies to **every** modal and multi-step flow: `/setup`, `/apple`, `/copilot`, `/profiles`, `/models`, `/diff`, `/sessions`, `/skills`, `/memory`, `/status`, `/help`, folder trust, permission confirm, and double `Ctrl+C` exit confirm.
- **Always centered flat pop-up cards** (`CSI <row>;<col>H`) — **never** dump linear CLI text (`⋯ Starting...`, `Profile name:`, `API Key:`, `Checking endpoint...`) from row 1 col 1.
- **Always clear (`\x1b[0m\x1b[2J\x1b[H`)** when entering a modal, between steps/repaints, and immediately upon exit.
- **Always restore viewport & mouse tracking** (`\x1b[?1000h\x1b[?1006h` + `\x1b[2;<rows-6>r` + `replay_session_viewport_h(...)`) when closing any modal while in chat mode.
- **Truncate long values** (`mw - 6`..`mw - 10` with `…`) so model lists, paths, and URLs never overflow the right edge of the card.
- **Structure:**
  - Header bar (`#14241F`): bold emerald title left, `q close` / `Esc cancel` right.
  - Body (`#0C1412`): padded rows, numbered items, `●` active indicator.
  - Footer (`#101A17`): concise key hints.
  - Input row (`#0C1412`): `❯ ` directly inside the modal.
- **Multi-step provider setup (`/setup`, `/apple`, `/copilot`):**
  - Step 1: pick provider (`1..8`), centered modal.
  - Step 2..N: URL (if custom), profile name, API key (skipped for `ollama`/`apple`), centered status card (`Checking endpoint...` / `Starting Apple FM`), model picker — all inside centered modal cards.
  - Final step: `Provider Saved` / `Apple Foundation Models Ready` / `Connected!` modal, then clear + restore chat viewport.
- Always disable SGR mouse tracking (`CSI ?1000l ?1006l`) while a modal/form is open and re-enable on return.

## 5. Interaction & Safety Rules
- **Clickable pills & shortcuts:**
  - `<mode>` (or `Shift+Tab`) cycles `ask -> auto-edit -> yolo`.
  - `<model>` cycles saved models (`models=a,b,c`).
  - `<provider>` switches profile while **preserving** `mode`, `effort`, and `fm_assist`.
  - `<effort>` cycles `low -> medium -> high`.
- **Sessions:** Human-friendly folder-based IDs (`<folder>`, `<folder>-2`, ...). Auto-copy `nw resume <id>` to clipboard (`pbcopy`) on exit.
- **Local Apple FM co-processor (`macOS 26+`):** `/apple` configures on-device `fm serve` (`system`, `pcc`); `/assist` toggles local tool-output distillation, smart `/compact`, and casual small-talk local routing (`save:fm` / `save:ollama`, `0 cloud tok`); `/refine <prompt>` sharpens prompts locally at 0 cloud tokens.
- **3-tier token saver:** (1) exact & multi-word pure praise/greetings hit instant `0 tok` reflex; (2) short casual chat routes to `save:fm` / `save:ollama` when enabled; (3) casual fallback to cloud uses a compact ~20-token system prompt (skipping tool schemas, `AGENTS.md`, `skills`, and `memory`). Coding/technical prompts always bypass straight to the full agent.
- **Read-only `cwd` safety:** Never send an empty `"messages":[]` array to the LLM API.
- **Clean errors:** Never dump raw `curl` output or leak SGR backgrounds across modals. Display `✗` or centered error modal with actionable hint.
