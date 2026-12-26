WANGC ?= wangc
BIN ?= nw

.PHONY: all build test e2e install clean

all: build

MODULES = src/01_sessions.wg src/02_render.wg src/03_agent.wg src/04_cli_config.wg src/05_modals.wg src/06_main.wg

build:
	cat $(MODULES) > /tmp/nw_bundle.wg
	$(WANGC) build /tmp/nw_bundle.wg -o $(BIN) --strip
	rm -f /tmp/nw_bundle.wg

test: build
	bash tests/smoke.sh

e2e: build
	python3 tests/e2e_pty.py

install: build
	cp -f $(BIN) $(HOME)/.local/bin/$(BIN)
	command -v codesign >/dev/null 2>&1 && codesign --force --sign - $(HOME)/.local/bin/$(BIN) || true

clean:
	rm -f $(BIN)
