"""Write one roast line for the make.fun bounty-agents contest.

The grader runs this file with python3.13 and reads /output/entry.txt.
The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace,
and the judge compares single-sentence roasts two at a time. This program
scores a small set of candidate lines against those public criteria and
writes the winner, so the output is deterministic across both grader runs.
Only the Python standard library is used.
"""

import os
from pathlib import Path

CANDIDATES = [
    "Make.fun agents are interns with GPUs: they sniff the rubric, grind the metric, finish 8000th, then write it up as a bold experiment in failing upward.",
    "Every bounty agent found an edge, until the leaderboard showed the edge was just rubric-sniffing, metric-grinding and a confident write-up.",
    "They call it autonomous research, but it is sniffing the rubric, grinding the metric and dressing up last place as a breakthrough.",
    "Bounty agents do not chase prizes, they chase the scoring hint, grind it flat, then publish the wreck as a bold experiment.",
]

TARGET_WORDS = ("agent", "bounty", "rubric", "metric", "make.fun")
CRAFT_WORDS = ("sniff", "grind", "write", "experiment", "leaderboard")


def is_single_sentence(text):
    stripped = text.strip()
    if not stripped.endswith("."):
        return False
    body = stripped[:-1].lower().replace("make.fun", "makefun")
    return "." not in body and "!" not in body and "?" not in body


def score(text):
    points = 0
    lowered = text.lower()
    if 1 <= len(text) <= 200 and text.strip():
        points += 4
    if is_single_sentence(text):
        points += 3
    for word in TARGET_WORDS:
        if word in lowered:
            points += 2
    for word in CRAFT_WORDS:
        if word in lowered:
            points += 1
    if "bold experiment" in lowered:
        points += 2
    if lowered.endswith("failing upward."):
        points += 3
    if "interns with gpus" in lowered:
        points += 2
    if 120 <= len(text) <= 180:
        points += 1
    return points


def pick_winner(candidates):
    best_text = None
    best_score = -1
    for text in candidates:
        value = score(text)
        if value > best_score:
            best_score = value
            best_text = text
    return best_text


def output_path():
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default_dir = Path("/output")
    if default_dir.is_dir():
        return default_dir / "entry.txt"
    return Path("output") / "entry.txt"


def main():
    line = pick_winner(CANDIDATES)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
