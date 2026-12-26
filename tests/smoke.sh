#!/usr/bin/env bash
set -euo pipefail

./nw version | grep -q "nw 0.0.1"
./nw help | grep -q "NumbaWang"
./nw doctor | grep -q "NumbaWang"
./nw "hello world" | grep -q "Prompt: hello world"

echo "PASS: NumbaWang smoke tests passed"
