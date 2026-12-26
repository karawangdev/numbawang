# NumbaWang (`nw`) Design System

Standard design guidelines for all `nw` terminal UI screens and panels.
All UI stays **100% pure Wang** in a single stripped binary (`~51 KB`).

## 1. Color Palette (KarawangDev Sanggabuana)
- **Teal (Logo top / accents):** `#2DD4BF` (`38;2;45;212;191`)
- **Emerald (Active state / primary):** `#34D399` (`38;2;52;211;153`)
- **Jade (Secondary bar):** `#10B981` (`38;2;16;185;129`)
- **Gold (Mode / highlights / version):** `#FBBF24` (`38;2;251;191;36`)
- **Error:** `#F87171` (`38;2;248;113;113`)
- **Text primary:** `#E6F2EC` (`38;2;230;242;236`)
- **Text muted:** `#64748B` / `#94A3B8`
- **Panel border:** `#1F2F2A` (`38;2;31;47;42`)
- **Input background:** `#0C1412` (`48;2;12;20;18`)

## 2. Responsive Breakpoints
- **Desktop (`>= 100` cols):** Split-pane header with `#1` logo left and bordered status card right.
- **Medium (`64..99` cols):** Centered header, full horizontal command bar.
- **Compact / Mobile (`< 64` cols):** Stacked compact header, short command hints.

## 3. Interaction & Layout Rules
- **Alternate screen buffer:** Always enter with `CSI ?1049h` and exit cleanly with `CSI ?1049l`.
- **Single active input box:** When the user submits a prompt, collapse the old 4-line input box into a 1-line transcript entry (`❯ <prompt>`). Never leave duplicate input boxes on screen.
- **Clickable status bar:** Right-aligned `<provider> · <model> · <mode> · <effort>`.
  - Clicking `<provider>` switches profile while preserving `mode` and `effort`.
  - Clicking `<model>` cycles saved models (`models=a,b,c`).
  - Clicking `<mode>` (or `Shift+Tab`) cycles `ask -> auto-edit -> yolo`.
  - Clicking `<effort>` cycles `low -> medium -> high`.
- **Mouse tracking safety:** Disable SGR mouse tracking (`CSI ?1000l ?1006l`) during linear forms (`/setup`, `/profiles`) and re-enable on return.
- **Framed TUI panels:** Prefer boxed panels (e.g. `/profiles`) with numbered items, `●` active marker, and 1-key actions (`1..9`, `n`, `e <n>`, `d <n>`, `q`).
- **Clean errors:** Never dump raw `curl` output into chat or save errors into session history. Show `✗` + short actionable hint (`→ Run /setup...`).
- **Sessions:** Human-friendly folder-based IDs (`<folder>`, `<folder>-2`, ...). On `/quit` or `Ctrl+C`, print `Resume this chat: nw resume <id>`.
