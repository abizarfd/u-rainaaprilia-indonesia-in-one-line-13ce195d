#!/usr/bin/env python3
"""Indonesia in One Line -- entry program.

Writes one promotional line about Indonesia to /output/entry.txt.
The line is judged pairwise on vividness, persuasiveness and how badly
the reader wants to book a flight. Gate: 1-280 characters, not only
whitespace. Local runs may point OUTPUT_PATH elsewhere so the shared
/output/entry.txt is never touched by a test.
"""

import os
import sys

LINE = (
    "At sunrise on Mount Bromo, you stand above a sea of clouds while "
    "the volcano breathes below you \u2014 and suddenly your return "
    "ticket feels like a mistake."
)

MAX_CHARS = 280


def check_line(text):
    """Return the list of gate problems for the line (empty means valid)."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append("line is %d characters, over the 280 limit" % len(text))
    return problems


def audit_line(text):
    """Self-audit the line against the judge brief, printed by --audit.

    Checks, in the brief's own order: plainly about Indonesia, one
    concrete thing a reader can stand in, a booking urge, no filler
    words, and a fresh twist in the last word instead of a negation.
    Returns the list of findings (empty means every check passed).
    """
    findings = []
    lowered = text.lower()
    if "indonesia" not in lowered and "bromo" not in lowered:
        findings.append("no Indonesia anchor in the line")
    concrete = ("bromo", "sea of clouds", "volcano", "sunrise")
    if not any(word in lowered for word in concrete):
        findings.append("no concrete thing the reader can see or stand in")
    if "ticket" not in lowered and "book" not in lowered:
        findings.append("nothing that pushes the reader to book now")
    filler = ("very", "amazing", "beautiful", "wonderful", "paradise")
    found = [word for word in filler if word in lowered]
    if found:
        findings.append("filler travel-ad words present: %s" % ", ".join(found))
    last = lowered.strip().rstrip(".").split()[-1]
    if last in ("never", "not", "no"):
        findings.append("line ends on a negation instead of a twist")
    if len(text) > MAX_CHARS:
        findings.append("line is over the 280-character gate")
    return findings


def main():
    if "--audit" in sys.argv[1:]:
        findings = audit_line(LINE)
        print("line: %s" % LINE)
        print("characters: %d" % len(LINE))
        if findings:
            for finding in findings:
                print("audit: %s" % finding)
            return 1
        print("audit: all checks passed")
        return 0
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print("invalid: %s" % problem, file=sys.stderr)
        return 1
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
