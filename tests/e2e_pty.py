#!/usr/bin/env python3
"""Permanent PTY end-to-end regression suite for NumbaWang (nw)."""
import fcntl
import os
import pty
import re
import select
import struct
import subprocess
import tempfile
import termios
import time

NW_BIN = os.environ.get("NW_BIN", "./nw")


def strip_ansi(s: str) -> str:
    s = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", s)
    s = re.sub(r"\x1b\][^\x07]*\x07", "", s)
    return s


def run_pty(cmd, cwd, actions, rows=28, cols=96):
    pid, fd = pty.fork()
    if pid == 0:
        os.chdir(cwd)
        os.execvp(cmd[0], cmd)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))
    out = b""

    def drain(wait=0.25):
        nonlocal out
        end = time.time() + wait
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.05)
            if r:
                try:
                    d = os.read(fd, 65536)
                    if not d:
                        break
                    out += d
                except OSError:
                    break

    drain(0.5)
    for data, wait in actions:
        try:
            os.write(fd, data)
        except OSError:
            break
        drain(wait)
    try:
        os.close(fd)
    except OSError:
        pass
    try:
        _, status = os.waitpid(pid, os.WNOHANG)
        if status == 0:
            os.kill(pid, 9)
            _, status = os.waitpid(pid, 0)
    except Exception:
        status = 0
    return os.waitstatus_to_exitcode(status), out.decode("utf-8", "replace")


def main():
    nw_abs = os.path.abspath(NW_BIN)
    fails = []

    def check(name, cond, detail=""):
        print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f" ({detail})" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    with tempfile.TemporaryDirectory(prefix="nw_suite_") as tmp:
        subprocess.run(["git", "init", "-q"], cwd=tmp, check=True)

        # 1. Folder trust reject
        rc, raw = run_pty([nw_abs], tmp, [(b"3", 0.25)])
        t = strip_ansi(raw)
        check("trust modal rejects cleanly", "Confirm folder trust" in t and "Exited: folder not trusted." in t and rc == 0)

        # 2. Trust -> 0-tok -> double Ctrl+C -> clipboard resume
        rc, raw = run_pty([nw_abs], tmp, [(b"1", 0.3), (b"halo\r", 0.4), (b"\x03", 0.2), (b"\x03", 0.3)])
        t = strip_ansi(raw)
        check("0-tok reply + double Ctrl+C modal", "0 tok" in t and "Exit NumbaWang?" in t and rc == 0)
        clip = subprocess.check_output(["pbpaste"]).decode().strip()
        check("auto-copy resume command on exit", clip.startswith("nw resume "), repr(clip))
        sid = clip.split(" ", 2)[2] if clip.startswith("nw resume ") else ""

        # 3. --conversation=<sid> replays persisted 0-tok reply
        if sid:
            _, raw = run_pty([nw_abs, f"--conversation={sid}"], tmp, [(b"1", 0.3), (b"\x03", 0.2), (b"\x03", 0.25)])
            check("--conversation=<id> replays 0-tok", "0 tok" in strip_ansi(raw))
            sf = os.path.expanduser(f"~/.config/numbawang/sessions/{sid}.jsonl")
            if os.path.exists(sf):
                os.remove(sf)

        # 4. Palette live filter (/prov -> /copilot)
        _, raw = run_pty([nw_abs], tmp, [(b"1", 0.25), (b"/prov", 0.25), (b"\x1b", 0.15), (b"\x03", 0.15), (b"\x03", 0.2)])
        t = strip_ansi(raw)
        check("palette /prov matches /copilot", "Commands" in t and "/copilot" in t)

        # 5. All GUI modals open cleanly
        for key, needle, label in [
            (b"/sessions\r", "Sessions", "/sessions modal"),
            (b"/skills\r", "Skills (SKILL.md)", "/skills modal"),
            (b"/memory\r", "Memory", "/memory modal"),
            (b"/status\r", "Status", "/status modal"),
            (b"/models\r", "Models", "/models modal"),
            (b"/profiles\r", "Profiles", "/profiles modal"),
            (b"/setup\r", "Setup Provider", "/setup modal"),
            (b"/help\r", "Commands", "/help modal"),
        ]:
            _, raw = run_pty([nw_abs], tmp, [(b"1", 0.25), (key, 0.35), (b"q", 0.15), (b"\x03", 0.15), (b"\x03", 0.2)])
            check(label, needle in strip_ansi(raw))

        # 6. Typed slash command with args (/mode yolo)
        _, raw = run_pty([nw_abs], tmp, [(b"1", 0.25), (b"/mode yolo\r", 0.3), (b"\x03", 0.15), (b"\x03", 0.2)])
        check("typed /mode yolo via palette", "Mode set to:" in strip_ansi(raw))

        # 7. Multi-paste collapse (10 images -> single summary badge)
        actions = [(b"1", 0.25)]
        for i in range(10):
            actions.append((f"\x1b[200~[Image #{i}](/tmp/17983234{i:04d}.png)\x1b[201~".encode(), 0.04))
        actions += [(b"\x03", 0.2), (b"\x03", 0.2)]
        _, raw = run_pty([nw_abs], tmp, actions)
        check("10 consecutive image pastes collapse cleanly", "[10 pasted" in strip_ansi(raw))

        # 8. Zero python3 inside src/
        py_hits = subprocess.run(["grep", "-rn", "python3", "src/"], capture_output=True, text=True)
        check("zero python3 calls in src/", py_hits.returncode != 0, py_hits.stdout)

    if fails:
        print(f"\nFAILED ({len(fails)}): {fails}")
        raise SystemExit(1)
    print("\nALL E2E PTY SUITE CHECKS PASSED!")


if __name__ == "__main__":
    main()
