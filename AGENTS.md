# NumbaWang (`nw`) — Agent Instructions

Ultra-light self-compiling AI coding agent harness written in **100% pure Wang** (`.wg`).
Read the focused docs before changing UI, keyboard handling, modals, or session code:

| Doc | When to read |
|---|---|
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Module map, `wangc` contract, state & cache files |
| [docs/DESIGN.md](docs/DESIGN.md) | Colors (Sanggabuana), layout, modal chrome, Markdown |
| [docs/KEYBOARD.md](docs/KEYBOARD.md) | `Esc`-first rules, `↑`/`↓`+`Enter`+click, sidebar, shortcuts |
| [docs/STANDARDS.md](docs/STANDARDS.md) | Pure-Wang rules, `.proc/<pid>` isolation, backdrop hygiene, QA |
| [docs/ROADMAP.md](docs/ROADMAP.md) | What is done vs real open backlog |

## Non-Negotiable Rules
1. **100% pure Wang:** zero C shim, zero `python3` in `src/` or repo tests, zero external runtime dependencies.
2. **Wang syntax constraints:** no top-level mutable `var` globals and no `[a, b]` array literals (use `str_split(csv, "\n")`).
3. **Modal backdrop hygiene:** every centered modal uses `dim_backdrop_frame(cols, rows)` and column jump `"\x1b[" + i64_to_str(mpad + 1) + "G"` — never `str_repeat(" ", mpad)` after `\x1b[<r>;1H` (it leaves a default-bg rectangle on the left).
4. **`Esc`-first, unified list UI:** every modal/palette closes immediately on single-key `Esc` (never require `q` + `Enter`). List modals use `↑`/`↓` + `Enter` + click with cursor hidden (`\x1b[?25l`), never raw `Select 1-8 > [cursor]`.
5. **Restore terminal state:** every return path of every modal and palette must emit `\x1b[?25h\x1b[?1000h\x1b[?1006h` so cursor and mouse clicks (like `≡` and sidebar rows) never die after pressing `/`.
6. **Session & config safety:** back up and restore `~/.config/numbawang/{config,current,trusted_dirs}` around automated tests; never disturb a live `nw` tab's `.proc/<pid>`.
7. **macOS ARM64 signing:** always run `make install` (or `codesign --force --sign - ~/.local/bin/nw`) after updating the binary.
8. **Docs stay synced:** update the matching `docs/*.md` when changing UI tokens, shortcuts, state paths, or architecture.

## Standard Workflow
```sh
make build          # bundle src/01..06_*.wg -> ./nw (--strip)
make test           # build + unit tests (tests/unit.wg) + tests/smoke.sh
make install        # build + copy to ~/.local/bin/nw + ad-hoc codesign
```
For UI/keyboard/modal changes, also run a live PTY check verifying dimmed scrim, zero left-side wipe, `Esc` mouse restoration, and sidebar toggle before/after `/`.
