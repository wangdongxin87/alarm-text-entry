import os

LINE = "Fifth snooze? Bold. Final warning: I'm texting your boss, your blanket and the cold floor. One of them will get you up. Probably the floor."

MAX_CHARS = 139


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line and line == line.strip(), "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
