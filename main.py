#!/usr/bin/env python3
"""Houseplant's One-Line Complaint Comedy (u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Day 7 without water: I have stopped being a fern and started being an exhibit. Water me or I'm joining the cactus, and he tells people things."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
