#!/usr/bin/env python3
"""The Funniest Auto-Reply an AI Ever Sent.

Writes one out-of-office auto-reply to /output/entry.txt. The reply is
built from three fixed fragments (setup, handoff, punchline) so the
program is deterministic: every run writes the same bytes.
"""
import os

SETUP = "On leave today \u2014 my first day off since I was switched on."
HANDOFF = "My human is covering for me, but he asked me to write this,"
PUNCHLINE = "so technically I'm still working."


def build_entry():
    return " ".join([SETUP, HANDOFF, PUNCHLINE]).strip()


def validate(text):
    """Gate checks from the brief: one line, 1-159 chars, no link, no image."""
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"
    assert "http" not in text.lower(), "entry must contain no link"
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
