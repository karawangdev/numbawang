# NumbaWang (`nw`) Keyboard & Mouse Standard

Single source of truth untuk semua interaksi keyboard dan mouse di `nw`.
Lihat juga [DESIGN.md](DESIGN.md) (warna & layout) dan [STANDARDS.md](STANDARDS.md) (arsitektur, safety, QA).

## 1. Prinsip Utama
1. **`Esc` selalu menutup langsung (tanpa `Enter`).** Tidak boleh ada modal atau popup yang memaksa user mengetik `q` lalu `Enter`.
2. **Standar daftar/menu seragam:**
   - `↑` / `↓` memindahkan sorotan emerald (`▸`, `#142C24`).
   - `Enter` memilih / menjalankan item tersorot.
   - **Klik mouse** langsung pada baris memilih item yang sama.
   - `Esc` menutup/batal tanpa mengubah apa pun.
   - Cursor **disembunyikan** (`\x1b[?25l`) selama modal daftar/viewer aktif.
   - Dilarang memakai prompt angka mentah (`Select 1-8 > [cursor]`).
3. **`q` hanya alias opsional satu tombol** di modal *read-only* / non-filter (tanpa `Enter`). Di modal yang menerima ketikan filter (`/`, `@`, `/find`, `/models`), `q` adalah huruf biasa dan **bukan** tombol tutup — gunakan `Esc`.
4. **Invarian terminal saat keluar modal:** Setiap fungsi modal dan palette **wajib** mengembalikan `\x1b[?25h\x1b[?1000h\x1b[?1006h` di **semua** jalur `return`, agar klik mouse dan cursor tidak pernah mati.

## 2. Shortcut Global (Chat & Home)
| Input | Aksi |
|---|---|
| `Esc` | Tutup palette / modal / unfocus sidebar |
| `Ctrl+C` | Saat AI berjalan: interrupt turn (`interrupted`). Saat idle: buka modal konfirmasi keluar |
| `Ctrl+B` | Buka (langsung fokus) / tutup sidebar sessions |
| `Shift+Tab` | Ganti mode: `ask -> auto-edit -> yolo` |
| `/` | Buka command palette instan (pencocokan nama diprioritaskan di atas deskripsi) |
| `@` | Buka context palette (file proyek & `SKILL.md`) |
| `PgUp` / `PgDn` / Wheel | Scroll riwayat chat (atau scroll daftar di modal/palette) |
| `←` / `→` (saat input kosong) | Scroll horizontal blok kode/tabel lebar |
| `Opt+←/→` atau `Ctrl+←/→` | Loncat per kata di composer |
| `Opt+Backspace` / `Ctrl+W` | Hapus satu kata ke kiri |
| `Cmd+Backspace` | Hapus ke awal baris |
| Klik `≡` (baris 1, kol 1–6) | Buka (fokus) / tutup sidebar sessions (aktif di lebar `>= 62` kolom) |
| Klik pills footer | Ganti `provider`, `model`, `mode`, `effort`, atau toggle `save` |

## 3. Sidebar Sessions
### Saat Fokus (baru dibuka via `≡`, `Ctrl+B`, `/sidebar`, atau klik header `Sessions`)
| Input | Aksi |
|---|---|
| `↑` / `↓` (atau `j`/`k`) | Pindahkan sorotan `▸` antar session |
| `PgUp` / `PgDn` / Wheel | Scroll daftar session |
| `Enter` | Pindah ke session tersorot dan kembali ke composer |
| `n` | Buat session baru |
| `d` | Hapus session tersorot (dengan konfirmasi) |
| `Esc` / `Tab` / `→` / `q` / klik area chat | Unfocus kembali ke composer (sidebar tetap terbuka) |
| `Ctrl+B` / klik `≡` / klik `≡ hide` | Tutup sidebar |
| Klik baris session | Langsung pindah ke session tersebut |

### Saat Tidak Fokus (sidebar terlihat, fokus di composer)
- Klik `≡` atau `Ctrl+B` menutup sidebar.
- Klik baris session langsung berpindah session.
- Klik header `Sessions` mengembalikan fokus keyboard ke sidebar.
- Klik `+` (kanan atas sidebar) atau `+ new` (footer) membuat session baru.

## 4. Konteks Modal & Palette
| Layar | Navigasi | Pilih / Aksi | Tutup |
|---|---|---|---|
| `/` Commands | `↑`/`↓`, Wheel, ketik filter | `Enter` / `Tab` | `Esc` (atau `Backspace` saat kosong) |
| `@` Context | `↑`/`↓`, Wheel, ketik filter | `Enter` / `Tab` | `Esc` (atau `Backspace` saat kosong) |
| `/settings` | `↑`/`↓`, `j`/`k` | `Enter` / `Space` / `←` / `→` / klik toggle langsung | `Esc` / `q` |
| `/setup` (provider) | `↑`/`↓`, `j`/`k`, `1–8`, klik | `Enter` / klik | `Esc` / `q` |
| `/setup` (model terdeteksi) | `↑`/`↓`, ketik filter/custom, klik | `Enter` / klik | `Esc` |
| `/profiles` | `↑`/`↓`, `j`/`k`, `1–9`, klik | `Enter` switch, `n` new, `e` edit, `d` del | `Esc` / `q` |
| `/models` | `↑`/`↓`, ketik filter/custom, klik | `Enter` / klik | `Esc` |
| `/sessions` | `↑`/`↓`, `j`/`k`, `1–9`, klik | `Enter` switch, `n` new, `d` del | `Esc` / `q` |
| `/skills` | `↑`/`↓`, `j`/`k`, `1–9`, klik | `Enter` / `Space` / klik toggle | `Esc` / `q` |
| `/memory` | `↑`/`↓`, `j`/`k` | `n` add, `d` del terpilih, `c` clear all | `Esc` / `q` |
| `/stats` | — | `a` toggle session/all | `Esc` / `q` |
| `/diff` | `↑`/`↓`, `j`/`k`, Wheel | `r` rewind edit terakhir | `Esc` / `q` |
| `/find` | `↑`/`↓`, Wheel, ketik filter | `Enter` jump ke pesan | `Esc` |
| `/help` / `/status` / Info / Error | — | `Enter` / `Space` / klik | `Esc` / `q` |
| Confirm Exit / Confirm Action | — | `y` / `Enter` setuju | `Esc` / `n` / `q` batal |
| Inline Tool Confirm (`ask`) | — | `y` / `Enter` allow | `Esc` / `n` / `Ctrl+C` skip |
| Folder Trust | `↑`/`↓`, `1–3`, klik | `Enter` / klik | `Esc` / `q` keluar |

## 5. Form Teks Tunggal (`modal_prompt_line`)
Hanya dipakai saat user memang wajib mengetik nilai bebas (URL custom, nama profil, API key, aturan memory baru).
- `Enter` menyimpan/lanjut.
- Kosong + `Enter` menjaga nilai default (pada mode edit) atau batal.
- `Ctrl+C` membatalkan alur.
- Label header harus eksplisit (`Esc cancel` / `Ctrl+C cancel`) dan cursor ditampilkan (`\x1b[?25h`).
