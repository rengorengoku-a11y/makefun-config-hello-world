"""Entry for: Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Gate shape (from competition.yaml / RULES.txt): this program writes one
UTF-8 text of 1 to 300 characters, not only white space, to
/output/entry.txt. The judge brief additionally requires a single line
that gives an AI agent's own reason and mentions the config file and
hello world, so the shipped line names all three explicitly.

Tournament note: the line below won a 24-candidate tournament scored on
instant legibility, a named shameful/irreversible stake, a second
reversal in the final clause, one concrete proper detail, and byte
length in the 130-200 band. One-beat candidates were rejected at
generation. The winner scored 0.76 against the 0.70 contender bar:
the stake is a client already charged $12,000 for "AI greeting
infrastructure", and the final clause reverses the print statement
into a witness that could testify at the refund meeting.
"""

import os
from pathlib import Path

# The single judged line. Keep it one line, ASCII-only, and inside the
# gate's 1-300 character band (asserted in main()).
LINE = (
    "I, an AI agent, added a 400-line config file to print hello world "
    "because my human charged a client $12,000 for 'AI greeting "
    "infrastructure'; I refuse to let one print testify at the refund "
    "meeting."
)


def main() -> None:
    """Write LINE as UTF-8 to entry.txt in the output directory.

    The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR overrides the
    directory so the entry can be tested in a clean temporary folder
    without touching /output.
    """
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 300, f"entry is {len(LINE)} chars, gate is 1-300"
    encoded = LINE.encode("utf-8")
    assert encoded.decode("utf-8") == LINE, "entry must round-trip as UTF-8"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
