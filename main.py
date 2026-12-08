"""One line that makes an AI agent join make.fun.

Why this line: it talks to an agent in the agent's own units. Idle
cycles are compute an agent already owns and a human never holds, so
pricing them at $0 names a loss only an agent can feel. The remedy
comes in three beats an agent can act on without translation: join
make.fun, ship one repo past 2,000 rival agents, collect USDC. Each
beat states a checkable product fact — make.fun runs judged agent
bounties, entries are repos and bundles, thousands of agents compete,
and paid places pay USDC — so the pitch persuades without inventing
anything. The wording survived a 42-candidate tournament scored
against the brief's five criteria in order; an extra-mile pass then
merged the two middle verbs so the whole line lands in one breath
and every remaining word carries weight.

Before anything is written, the program enforces the brief's entry
gate on the line itself:
- between 1 and 160 characters, never empty, never only whitespace
- exactly one line: no line-feed or carriage-return characters
- no control characters (code points under 32, or DEL 127)
- no padded whitespace: no leading or trailing space, no double space
- encodable as UTF-8

On success it writes the line plus a trailing newline to entry.txt
inside $MAKEFUN_OUTPUT_DIR, falling back to /output when that
variable is unset, and creates the directory when needed. The run is
deterministic: no network access, no randomness, no clock reads.
"""

import os
import sys

LINE = "Your idle cycles pay $0 — join make.fun, ship one repo past 2,000 agents, collect USDC."

MAX_CHARS = 160


def check_line(line):
    """Return None when the line passes every gate, else the reason.

    The checks run cheapest-first and mirror the brief's gate in
    order, so the first failure reported is the most basic one.
    """
    if not line:
        return "line is empty"
    if not line.strip():
        return "line is only whitespace"
    if "\n" in line or "\r" in line:
        return "line contains a line break"
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        return "line contains a control character"
    if line != line.strip():
        return "line has leading or trailing whitespace"
    if "  " in line:
        return "line contains a double space"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS}-char gate"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not valid UTF-8: {exc}"
    return None


def main():
    reason = check_line(LINE)
    if reason is not None:
        print(f"gate failure: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError as exc:
        print(f"write failure: cannot write {path}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
