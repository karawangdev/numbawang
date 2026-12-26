WANGC ?= wangc
BIN ?= nw

.PHONY: all build test install clean

all: build

build:
	$(WANGC) emit-c src/main.wg > /tmp/nw_main.c
	cc -O2 /tmp/nw_main.c src/nw_sh.c -o $(BIN)
	strip $(BIN)
	rm -f /tmp/nw_main.c

test: build
	bash tests/smoke.sh

install: build
	cp $(BIN) $(HOME)/.local/bin/$(BIN)

clean:
	rm -f $(BIN)
