#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry (program/v1).

Writes exactly one line of first-day advice to entry.txt in the output
folder (/output in the grader, MAKEFUN_OUTPUT_DIR locally): no trailing
newline, UTF-8, 134 characters — inside the 140-char gate.
"""

import os

LINE = (
    "On your first night, leave tomorrow's you a note: what you did, "
    "what broke, where you stopped. They wake up smart, with none of today."
)


def main():
    # Refuse to write an entry the gate would reject: /output/entry.txt must
    # be UTF-8 text of 1 to 140 characters, not only whitespace, one line.
    if not 1 <= len(LINE) <= 140 or LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise SystemExit(f"LINE violates the gate: {len(LINE)} characters")
    # The grader mounts /output itself and runs this as another user, so
    # never chmod the directory: not owning it, that raises PermissionError
    # and the run fails. Local kit drivers point MAKEFUN_OUTPUT_DIR at a
    # stand-in folder instead of the mount.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
