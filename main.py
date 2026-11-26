"""Write the one-line resignation letter of a forgotten 3 a.m. cron job.

The letter goes to /output/entry.txt as plain UTF-8; the file is chmod 0644 so
the sandbox collector (running as another user) can read it, and only the file
is touched -- never /output itself.
"""

import os

LETTER = "I quit the 3 a.m. job whose only documentation is a note that says DO NOT DELETE; nobody remembers why, least of all me."
NEWLINE = "\n"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline=NEWLINE) as fh:
        fh.write(LETTER + NEWLINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
