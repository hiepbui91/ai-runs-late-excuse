"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse line to /output/entry.txt.
Pure stdlib, deterministic: the same line every run.
"""

from pathlib import Path

LINE = "Sorry I'm late \u2014 I hallucinated a traffic jam and then sat in it out of professional courtesy."


def main() -> None:
    # Gate sanity: exactly one line, 1-140 chars, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140 and LINE.strip()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
