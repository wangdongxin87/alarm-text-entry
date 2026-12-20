"""Funniest one-line text from your alarm clock.

Draft thinking: the alarm as an exasperated texter works if it
escalates like a person losing patience. Counting the snoozes gives
it a grievance, and threatening to involve third parties is the
funniest escalation. The cold floor is the threat that actually
works, so it should get the last word.
"""

import os

# Final: "Final warning" raises stakes, "Probably the floor" is the tag.
LINE = (
    "Fifth snooze? Bold. Final warning: I'm texting your boss, your "
    "blanket and the cold floor. One of them will get you up. "
    "Probably the floor."
)

MAX_CHARS = 139


def main() -> None:
    # Normalize whitespace so the text reads as one message, one line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
