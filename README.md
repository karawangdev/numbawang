# NumbaWang (`nw`)

Ultra-light **self-compiling** AI coding agent harness written in pure **Wang** (`.wg`).

> *"NumbaWang!"* — tiny native binary, instant startup, built for dogfooding inside [`wterm`](https://github.com/madnaen/wterm).

## Core Ideas
- **Ephemeral Native Tools (`nw tool new <name>`):** scaffold and compile tiny `.wg` micro-tools into `~/.numbawang/tools/` in under 1 second.
- **Proof-First Loop (`nw prove [cmd]`):** refuses to declare victory until tests pass (`NUMBAWANG!`).
- **Zero-Bloat Binary:** pure Wang, ~33 KB, instant startup.

## Quick Start

```bash
make build
make install   # installs `nw` to ~/.local/bin/nw
nw doctor
nw init
nw tool new greet
nw tool list
nw prove "make test"
```

## License

MIT
