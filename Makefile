WANGC ?= wangc
BIN ?= nw

.PHONY: all build test test-unit e2e install clean

all: build

MODULES = src/01_sessions.wg src/02_render.wg src/03_agent.wg src/04_cli_config.wg src/05_modals.wg src/06_main.wg
LIB_MODULES = src/01_sessions.wg src/02_render.wg src/03_agent.wg src/04_cli_config.wg src/05_modals.wg

build:
	cat $(MODULES) > /tmp/nw_bundle.wg
	$(WANGC) build /tmp/nw_bundle.wg -o $(BIN) --strip
	rm -f /tmp/nw_bundle.wg

test-unit:
	cat $(LIB_MODULES) tests/unit.wg > /tmp/nw_unit.wg
	$(WANGC) build /tmp/nw_unit.wg -o /tmp/nw_unit --strip
	rm -f /tmp/nw_unit.wg
	command -v codesign >/dev/null 2>&1 && codesign --force --sign - /tmp/nw_unit >/dev/null 2>&1 || true
	/tmp/nw_unit; rc=$$?; rm -f /tmp/nw_unit; exit $$rc

test: build test-unit
	bash tests/smoke.sh

e2e: build
	$(WANGC) build tests/e2e.wg -o /tmp/nw_e2e --strip
	command -v codesign >/dev/null 2>&1 && codesign --force --sign - /tmp/nw_e2e >/dev/null 2>&1 || true
	NW_BIN=./$(BIN) /tmp/nw_e2e; rc=$$?; rm -f /tmp/nw_e2e; exit $$rc

install: build
	cp -f $(BIN) $(HOME)/.local/bin/$(BIN)
	command -v codesign >/dev/null 2>&1 && codesign --force --sign - $(HOME)/.local/bin/$(BIN) || true

clean:
	rm -f $(BIN)
