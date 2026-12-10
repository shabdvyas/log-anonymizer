#!/usr/bin/env python3
"""Log Anonymizer - redact emails, IPs, card numbers and tokens from log text."""
import argparse
import re
import sys

PATTERNS = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[EMAIL]"),
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "[IP]"),
    (re.compile(r"\b(?:\d[ -]?){13,16}\b"), "[CARD]"),
    (re.compile(r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*\S+"), r"\1=[REDACTED]"),
    (re.compile(r"\b[A-Za-z0-9]{32,}\b"), "[TOKEN]"),
]

def anonymize(text):
    count = 0
    for pattern, replacement in PATTERNS:
        text, n = pattern.subn(replacement, text)
        count += n
    return text, count

def main():
    p = argparse.ArgumentParser(description="Redact sensitive data from log files.")
    p.add_argument("input", nargs="?", help="Input log file (default: stdin)")
    p.add_argument("--output", help="Output file (default: stdout)")
    a = p.parse_args()
    text = open(a.input).read() if a.input else sys.stdin.read()
    clean, count = anonymize(text)
    if a.output:
        with open(a.output, "w") as f:
            f.write(clean)
        print("Redacted %d item(s) -> %s" % (count, a.output))
    else:
        print(clean, end="")
        print("[redacted %d item(s)]" % count, file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())
