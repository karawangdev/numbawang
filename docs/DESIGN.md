# NumbaWang (`nw`) Design System

Single source of truth for all `nw` terminal UI screens, modals, and runtime rules.
All UI stays **100% pure Wang** in a single stripped binary (`~51 KB`, zero C shim).

## 1. Color Palette (KarawangDev Sanggabuana)
- **Teal (Logo top / `#`):** `#2DD4BF` (`38;2;45;212;191`)
- **Emerald (Active state / primary):** `#34D399` (`38;2;52;211;153`)
- **Jade (Secondary bar):** `#10B981` (`38;2;16;185;129`)
- **Forest (Logo shadow):** `#059669` (`38;2;5;150;105`)
- **Gold (`1` / provider / highlights):** `#FBBF24` (`38;2;251;191;36`)
- **Error:** `#F87171` (`38;2;248;113;113`)
- **Text primary:** `#E6F2EC` (`38;2;230;242;236`)
- **Text muted:** `#64748B` / `#94A3B8`
- **Top bar bg:** `#0A100E` (`48;2;10;16;14`)
- **Card / Modal body bg:** `#0C1412` (`48;2;12;20;18`)
- **Modal header bg:** `#14241F` (`48;2;20;36;31`)
- **Modal footer bg:** `#101A17` (`48;2;16;26;23`)

## 2. Layout Architecture
- **Alternate screen buffer:** Always enter with `CSI ?1049h` and exit cleanly with `CSI ?1049l`.
- **Real terminal height:** Read via `stty size < /dev/tty` (never trust non-TTY `tput lines`).
- **Pinned top bar (row 1):**
  - Left: `#1 nw` (teal `#`, gold `1`, bold `nw`) — never scrolls away in chat mode.
  - Right: `● <provider> · <session_id> · <git_branch>  v0.0.5` (green dot when configured, red when `none`).
- **Centered home screen:**
  1. Announcement badge above logo: `✦ v0.0.5 · /profiles & clickable pills`
  2. `#1` Sanggabuana logo + 1-line gap + `NumbaWang · "That's NumbaWang!"`
  3. **Flat borderless** `#0C1412` composer card (3 padded rows, **no** ASCII `╭─╮│╰─╯` borders).
  4. Colored pill badges **below** the card: ` provider `  ` model `  ` mode `  ` effort ` (all clickable).
  5. Quiet starter hints row below pills.
- **Chat mode:**
  - Smooth transition from home screen on first message.
  - Bottom-pinned flat `#0C1412` composer card + matching colored pill badges.
  - Conversation scrolls above with `┃` emerald left accent for user messages.

## 3. Pop-up Modals (`/setup`, `/profiles`)
- Must be rendered as **centered flat pop-up modals** over the current screen (`CSI <row>;<col>H`).
- Never dump linear CLI menus from row 1, col 1.
- Structure:
  - Header bar (`#14241F`): bold emerald title left, `q close` right.
  - Body (`#0C1412`): padded rows, numbered items, `●` active indicator.
  - Footer (`#101A17`): concise key hints.
  - Input row (`#0C1412`): `❯ ` directly inside the modal.
- Always disable SGR mouse tracking (`CSI ?1000l ?1006l`) while a modal/form is open and re-enable on return.

## 4. Interaction & Safety Rules
- **Clickable pills:**
  - `<mode>` (or `Shift+Tab`) cycles `ask -> auto-edit -> yolo`.
  - `<model>` cycles saved models (`models=a,b,c`).
  - `<provider>` switches profile while **preserving** `mode` and `effort`.
  - `<effort>` cycles `low -> medium -> high`.
- **Sessions:** Human-friendly folder-based IDs (`<folder>`, `<folder>-2`, ...). Always print `Resume this chat: nw resume <id>` on exit (`/quit` or `Ctrl+C`).
- **Read-only `cwd` safety:** Never send an empty `"messages":[]` array to the LLM API when `.numbawang/sessions/` cannot be written.
- **Clean errors:** Never dump raw `curl` output or save errors to session history. Display `✗` + short actionable hint.
