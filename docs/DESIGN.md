# NumbaWang (`nw`) Design System

Single source of truth untuk **visual, warna, tipografi, layout, dan rendering Markdown** `nw`.
Dokumen standar lainnya dipisah agar ringkas dan mudah dicari:
- **[KEYBOARD.md](KEYBOARD.md)** — Standar keyboard & mouse (`Esc`-first, navigasi `↑`/`↓` + `Enter`, sidebar, shortcut global, daftar tombol tiap modal).
- **[STANDARDS.md](STANDARDS.md)** — Standar engineering, pure-Wang, isolasi session, backdrop/modal hygiene, token saver, dan checklist QA.
- **[ROADMAP.md](ROADMAP.md)** — Rencana pengembangan fitur.

## 1. Color Palette (KarawangDev Sanggabuana)
- **Teal (Logo top / `#` / composer accent / H1):** `#2DD4BF` (`38;2;45;212;191`)
- **Emerald (Active state / primary / H2 / list markers / `▸`):** `#34D399` (`38;2;52;211;153`)
- **Jade (Secondary bar):** `#10B981` (`38;2;16;185;129`)
- **Forest (Logo shadow):** `#059669` (`38;2;5;150;105`)
- **Gold (`1` / provider / highlights / italic / focused header):** `#FBBF24` (`38;2;251;191;36`)
- **Error:** `#F87171` (`38;2;248;113;113`)
- **Text primary:** `#E6F2EC` (`38;2;230;242;236`)
- **Text muted:** `#64748B` / `#94A3B8`
- **Backdrop scrim:** `#050908` (`48;2;5;9;8`) + chat text redup (`2;38;2;64;82;76`)
- **Top bar bg:** `#0A100E` (`48;2;10;16;14`)
- **Card / Modal body bg:** `#0C1412` (`48;2;12;20;18`)
- **Modal active row bg:** `#142C24` (`48;2;20;44;36`)
- **Sidebar focused row bg:** `#1A3A2F` (`48;2;26;58;47`)
- **Elevated composer bg:** `#14201D` (`48;2;20;32;29`)
- **Modal header bg:** `#14241F` (`48;2;20;36;31`)
- **Modal footer bg:** `#101A17` (`48;2;16;26;23`)

### Preset Tema Resmi Karawang (`/settings` → `Theme`)
Semua palet diambil langsung dari `karawangdev/karawang-theme` via helper `th_recolor()` di `src/01_sessions.wg` (preview instan saat di-toggle):
- **`sanggabuana` (default · dark):** `#090E0C` bg, `#E4ECE7` fg, `#34D399` emerald, `#2DD4BF` teal, `#E5B567` gold.
- **`pakisjaya` (light):** `#F7F5EE` bg, `#161B18` fg, `#047857` green, `#0F766E` teal, `#9A4809` amber, composer `#FFFFFF`, scrim `#E6E2D6`.
- **`industrial` (slate-dark):** `#1E242B` bg, `#DCE3EA` fg, `#E5A952` amber, `#56B6C2` steel cyan, header `#29323C`, scrim `#12161B`.

## 2. Layout Architecture
- **Alternate screen buffer:** Masuk dengan `CSI ?1049h`, keluar bersih dengan `CSI ?1049l`.
- **Responsive terminal sizing:** Refresh `cols` (`TIOCGWINSZ`) dan `rows` (`stty size < /dev/tty`) secara live. `input_chat()` polling resize setiap 100ms dan memicu reflow otomatis tanpa perlu menekan tombol.
- **Pinned top bar (row 1):**
  - Kiri: `≡  #1 NumbaWang` (`≡` emerald saat sidebar terbuka; teal `#`, gold `1`, bold `NumbaWang`).
  - Kanan: `● <provider> · <session_id> · <git_branch> [· ctx P%]  v0.0.5` (titik hijau saat aktif, merah saat `none`).
- **Collapsible sessions sidebar:**
  - Lebar `24` kolom untuk terminal `>= 90` kolom, `20` kolom untuk `62–89` kolom, sembunyi otomatis di `< 62` kolom.
  - Background `#0C1412`, border `│` di kanan; baris aktif bertanda `●` emerald, baris fokus keyboard bertanda `▸` gold.
  - Saat terbuka, viewport chat, floating date pill, composer, dan footer pills bergeser rapi ke `sb_w + 2 .. cols`.
- **Centered home screen:** Badge versi, logo `#1` Sanggabuana, wordmark, composer card rata tengah, pill status (`provider`, `model`, `mode`, `effort`, `save`), dan starter hint.
- **Chat mode:**
  - Composer card `#14201D` selebar `chat_w - 4` dengan aksen kiri `▌` teal di bagian bawah layar.
  - Bubble ` you ` rata kanan (dengan `HH:MM` redup di kiri); header balasan rata kiri `#1 <provider> · <model> · <effort> · <HH:MM> · ↑<in> ↓<out> tok`.
  - Divider tanggal inline (`────  Hari ini  ────`, `Kemarin`, `25 Des 2026`) + floating date pill saat scroll di chat multi-hari.
  - Spinner thinking inline dengan timer live & keterangan `Ctrl+C to interrupt`.
  - Tool trace dapat dilipat (`▸ N steps (...) · /trace to expand`).

## 3. Modal Anatomy
- Centered flat card dengan **dimmed chat backdrop** (`#050908` + teks chat redup di belakangnya, tanpa kotak abu-abu/kosong di sisi kiri).
- **Header (`#14241F`):** judul bold emerald di kiri, hint `Esc close` / `Esc cancel` di kanan.
- **Body (`#0C1412`):** baris ber-padding rapi, sorotan aktif `▸` (`#142C24`), indikator tersimpan `●` emerald, teks panjang dipotong dengan `…`.
- **Footer (`#101A17`):** ringkasan shortcut singkat (detail aturan di [KEYBOARD.md](KEYBOARD.md)).
- **Confirm card (`exit` / `action`):** 5 baris tepat di tengah dengan shadow halus `#020403` di kanan/bawah.
- **Inline tool confirm (`ask` mode):** 2 baris di bawah badge tool tanpa clear screen atau dim backdrop.

## 4. Markdown Rendering (`src/02_render.wg`)
- **Headings (`#`..`######`):** Marker `#` dibuang; `H1` bold underline teal, `H2` bold emerald, `H3` bold terang, `H4–H6` bold slate.
- **Emphasis:** `**bold**`/`__bold__`, `*italic*`/`_italic_` (aman untuk `snake_case`), `~~strike~~`, pill `` `inline code` `` (`#12201D` bg, teks teal).
- **Links & Images:** `[label](url)` underline teal (+ URL redup bila pendek & non-`file://`); `![alt](url)` → `[img: alt]`.
- **Lists:** Bullet bersarang (`•`, `◦`, `▪`), task list (`[ ]`, `[✓]`), list angka (`1.`, `2.`, `10.` bold emerald) dengan hanging indent.
- **Blocks:** Code block (header bahasa, `/copy`, syntax highlight, scroll horizontal `‹`/`›`), tabel box-drawing (`┌─┬─┐` + alignment + shrink otomatis), blockquote (`▎` emerald), horizontal rule (`────`).
- **Wrap-safe ANSI:** Render markdown inline sebelum `wrap_ansi()` agar style SGR tetap utuh saat berpindah baris.
