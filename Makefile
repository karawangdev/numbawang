WANGC ?= wangc
BIN ?= nw

.PHONY: all build test install clean

all: build

build:
	$(WANGC) build src/main.wg -o $(BIN) --strip

test: build
	bash tests/smoke.sh

install: build
	cp $(BIN) $(HOME)/.local/bin/$(BIN)

clean:
	rm -f $(BIN)
