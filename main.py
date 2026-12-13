"""Write the one-line excuse to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

# Insecurity, dressed up as architecture.
LINE = "Simple code looks unemployed, so I gave Hello World a 400-line config file."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
