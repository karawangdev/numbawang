#!/usr/bin/env bash
set -euo pipefail

./nw version | grep -q "nw 0.0.2"
./nw help | grep -q "NumbaWang"
./nw doctor | grep -q "TOOLS:"
./nw tool list >/dev/null
./nw prove "echo ok" | grep -q "NUMBAWANG!"
./nw "hello world" | grep -q "Prompt: hello world"

echo "PASS: NumbaWang smoke tests passed"
