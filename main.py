"""Your Mom's Most Repeated Line

Writes exactly one line (120 characters, limit 200) to /output/entry.txt as UTF-8.
"""

import os

LINE = "\"We have food at home\" — said while passing every restaurant, then serving rice with the confidence of a five-star chef."
MAX_CHARS = 200


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
