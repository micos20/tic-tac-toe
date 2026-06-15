"""Cross-platform raw single-keypress reader.

Abstracts terminal raw-mode key reading behind one helper so the rest of the code
is platform-independent (NFU-1). On Windows it uses :mod:`msvcrt`; on Linux and
macOS it uses :mod:`termios` + :mod:`tty`. :func:`read_key` returns one of the
abstract key tokens below, or the literal character for any other key.

Ctrl+C is not swallowed here — the underlying read raises / returns the interrupt
so the standard :class:`KeyboardInterrupt` can propagate and terminate the program
(INT-2).

# @relation(NFU-1, scope=file)
# @relation(INT-2, scope=file)
"""

from __future__ import annotations

import sys

# Abstract key tokens returned by read_key().
UP = "UP"
DOWN = "DOWN"
LEFT = "LEFT"
RIGHT = "RIGHT"
SPACE = "SPACE"
ENTER = "ENTER"

try:
    import msvcrt  # type: ignore

    _WINDOWS = True
except ImportError:  # pragma: no cover - exercised on POSIX
    _WINDOWS = False
    import termios
    import tty


def read_key() -> str:
    """Block until a key is pressed and return its abstract token or character.

    Arrow keys map to UP/DOWN/LEFT/RIGHT, the spacebar to SPACE, Enter to ENTER.
    Ctrl+C raises :class:`KeyboardInterrupt` (INT-2).

    @relation(INT-2, scope=function)
    @relation(NFU-1, scope=function)
    """
    if _WINDOWS:
        return _read_key_windows()
    return _read_key_posix()


def _read_key_windows() -> str:  # pragma: no cover - platform specific
    ch = msvcrt.getch()
    if ch in (b"\x00", b"\xe0"):
        # Special key: a second byte carries the scan code.
        code = msvcrt.getch()
        return {
            b"H": UP,
            b"P": DOWN,
            b"K": LEFT,
            b"M": RIGHT,
        }.get(code, "")
    if ch == b"\x03":  # Ctrl+C
        raise KeyboardInterrupt
    if ch == b" ":
        return SPACE
    if ch in (b"\r", b"\n"):
        return ENTER
    try:
        return ch.decode("utf-8", "ignore")
    except Exception:
        return ""


def _read_key_posix() -> str:  # pragma: no cover - platform specific
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x03":  # Ctrl+C
            raise KeyboardInterrupt
        if ch == "\x1b":  # ESC — possibly an arrow-key sequence "\x1b[A" etc.
            seq = sys.stdin.read(2)
            return {
                "[A": UP,
                "[B": DOWN,
                "[C": RIGHT,
                "[D": LEFT,
            }.get(seq, "")
        if ch == " ":
            return SPACE
        if ch in ("\r", "\n"):
            return ENTER
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
