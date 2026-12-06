"""One-line entry: AI Agents or Humans — Who Earns More by 2027?

Writes a single line (1-280 chars, UTF-8, no trailing newline) to
/entry.txt picking a side with its sharpest reason.

Stdlib only. No network, no secrets.
"""

import os

LINE = (
    "AI agents earn more by 2027: an agent's hourly wage is its "
    "electricity bill \u2014 three cents an hour \u2014 and it never "
    "sleeps, never quits, and never asks for a raise."
)

OUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUT_DIR, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    # Read back and verify byte-exact, no trailing newline.
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "output bytes do not match the line"
    assert not back.endswith(b"\n"), "trailing newline found"
    print(f"wrote {OUT_PATH}: {len(LINE)} chars, {len(data)} bytes")
    print(LINE)


if __name__ == "__main__":
    main()
