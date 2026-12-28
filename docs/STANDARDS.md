# NumbaWang (`nw`) Engineering & Quality Standards

Standar arsitektur, safety, modal hygiene, dan QA untuk repo `numbawang`.
Lihat juga [DESIGN.md](DESIGN.md) (warna & layout) dan [KEYBOARD.md](KEYBOARD.md) (interaksi keyboard & mouse).

## 1. Runtime & Bahasa
- **100% pure Wang (`.wg`)**: zero C shim, zero `python3` di `src/` atau test resmi repo, zero runtime dependency eksternal.
- **Urutan modul bundle (`Makefile`):** `01_sessions.wg` → `02_render.wg` → `03_agent.wg` → `04_cli_config.wg` → `05_modals.wg` → `06_main.wg`.
- **Target binary:** stripped Mach-O ARM64, selalu di-sign ad-hoc setelah copy ke `~/.local/bin/nw`:
  ```sh
  cp -f nw ~/.local/bin/nw && codesign --force --sign - ~/.local/bin/nw
  ```
- **Batasan Wang yang wajib diikuti:** tidak ada mutable top-level `var` global, dan tidak ada array literal `[a, b]` (gunakan `str_split(csv, "\n")`).

## 2. Session & Config Isolation
- Setiap proses `nw` menyimpan session aktifnya di `~/.config/numbawang/.proc/<pid>` (via `$PPID`), sehingga beberapa tab `nw` tidak pernah saling menimpa session atau link `nw resume <id>`.
- `set_active_session()` memangkas file `.proc/<pid>` milik proses yang sudah mati (tidak menyentuh tab `nw` yang masih aktif).
- Saat keluar, `nw resume <id>` hanya ditampilkan jika file `.jsonl` benar-benar ada; jika tidak, tampilkan `(no messages saved this session)`.
- **Aturan tes otomatis:** selalu backup dan restore `~/.config/numbawang/{config,current,trusted_dirs}` di sekitar test run.

## 3. Aturan Modal & Backdrop
- Semua modal centered **wajib** memakai:
  1. `dim_backdrop_frame(cols, rows)` untuk scrim `#050908` + chat redup (`\x1b[2;38;2;64;82;76m`) yang hanya tampil jika `/tmp/nw_vp.key` cocok dengan prefix `v19:<active_session_id>:`.
  2. Lompatan kolom `let mp: str = "\x1b[" + i64_to_str(mpad + 1) + "G"` — **dilarang** memakai `str_repeat(" ", mpad)` setelah `\x1b[<r>;1H` karena menghapus backdrop dengan background default terminal (muncul kotak abu-abu di kiri modal).
  3. Truncation teks (`vis_len` / `clip_utf8_plain`) agar tidak pernah meluap melewati tepi kanan kartu.
  4. Header `#14241F` (judul bold emerald kiri, `Esc close` / `Esc cancel` kanan), body `#0C1412`, footer `#101A17`.
  5. Restore `\x1b[?25h\x1b[?1000h\x1b[?1006h` di setiap jalur keluar modal/palette.
- **Konfirmasi tool saat `ask` mode** memakai `confirm_action_inline()` (2 baris tepat di bawah badge `run`/`edit`/`write`, tanpa clear screen).

## 4. Safety & Token Saver
- **3-tier token saver:**
  1. Sapaan/pujian pendek persis → reflex lokal `0 tok`.
  2. Chat santai pendek saat `fm_assist=on` → `save:fm` / `save:ollama` (`0 cloud tok`).
  3. Fallback cloud untuk chat santai → system prompt ringkas (~20 tok, tanpa schema tool/AGENTS/skills/memory). Prompt teknis selalu langsung ke agent penuh.
- **Distilasi output tool (`fm_distill_tool`):** lewati `LIST_DIR ` dan `OUTLINE ` (jaga output konkret apa adanya agar model tidak berhalusinasi error/nama file).
- **Read-only `cwd` safety:** jangan pernah mengirim array `"messages":[]` kosong ke API.
- **Error bersih:** jangan pernah dump raw `curl` atau bocorkan ANSI SGR; gunakan modal error terpusat dengan hint tindakan.

## 5. Checklist Verifikasi Sebelum Commit
1. `make build` sukses tanpa error/warning.
2. `make test` lulus (`tests/unit.wg` + `tests/smoke.sh`).
3. Tidak ada `str_repeat(" ", mpad)` tersisa di modal centered.
4. Uji PTY nyata pada area yang berubah:
   - Dimmed scrim tampil & tidak ada wipe background default di kiri modal.
   - `Esc` menutup langsung tanpa `Enter`, lalu mouse & cursor pulih (`\x1b[?1000h\x1b[?1006h\x1b[?25h`).
   - Klik `≡` dan klik session tetap berfungsi **setelah** membuka `/` palette.
   - Sidebar berfungsi pada lebar sempit (`80×26`) maupun lebar (`>= 90`).
5. Copy + `codesign --force --sign - ~/.local/bin/nw`.
