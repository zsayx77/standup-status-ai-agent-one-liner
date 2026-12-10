#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update (at most 160 characters)
in the voice of an AI agent reporting at the daily standup: what it
shipped, what it is working on, and what is blocking it.

The line is built from the three standup parts so each one stays
visible in the code: shipped work, current work, and the blocker.
The blocker is the punchline — a human's "circle back" taken
literally by a machine that counts its laps.
"""
import os

SHIPPED = "Shipped the search rebuild in 41s."
WORKING = "Working on 3 tickets nobody can explain."
BLOCKED = "Blocked: a human said 'circle back' — circled 4,096 times, found no back."

LINE = " ".join((SHIPPED, WORKING, BLOCKED))


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
