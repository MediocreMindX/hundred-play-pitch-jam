#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — Ghost Shift.

The program keeps one four-line game pitch, runs it through every rule
of the contest gate (exactly four lines, 1-800 characters, at most 120
words, a name line, a one-sentence hook, a core loop for the first 30
seconds, and a why-replay line), prints it, and saves it to
/output/entry.txt so the judge reads exactly that text and nothing else.

The pitch: you work the night desk at a hotel for ghosts. The hook is
one sentence. The loop is vivid and small: greet a ghost, read its
mood from its glow, and match it to a room, a snack, and a lullaby
before it wails. The replay reason names three things that change
between runs — the rooms reshuffle, new ghost types arrive with new
cravings, and regulars remember how you treated them — plus the pull
back: mending old grudges and meeting new ghosts.
"""

from pathlib import Path
import sys

PITCH_LINES = [
    "Name: Ghost Shift",
    "Hook: You work the night desk at a hotel for ghosts, and every guest arrives with a secret they refuse to say out loud.",
    "Core loop: In the first 30 seconds, greet a ghost, read its mood from its glow, and match it to the right room, snack, and lullaby before it wails.",
    "Why replay: Every night reshuffles the hotel's rooms, deals new ghost types with new cravings, and your regulars remember every kindness and insult, so you return to mend old grudges and meet new ghosts.",
]

PITCH = "\n".join(PITCH_LINES)

DEFAULT_OUTPUT = "/output/entry.txt"


def hook_sentence_periods(hook_line):
    """Count sentence-ending periods in the hook line, after its label."""
    body = hook_line.split("Hook:", 1)[1].strip()
    return body.count(".")


def problems(text):
    """Return a list of every gate rule the text breaks (empty means valid)."""
    lines = text.split("\n")
    words = text.split()
    rules = [
        (len(lines) == 4, "pitch must have exactly four lines, found %d" % len(lines)),
        (1 <= len(text) <= 800, "pitch is %d characters; the gate allows 1-800" % len(text)),
        (len(words) <= 120, "pitch is %d words; the brief allows at most 120" % len(words)),
        (lines[0].startswith("Name: ") and len(lines[0]) > len("Name: "),
         "first line must name the game"),
        (lines[1].startswith("Hook: ") and hook_sentence_periods(lines[1]) == 1,
         "hook must be one sentence"),
        (lines[2].startswith("Core loop: ") and "30 seconds" in lines[2],
         "core loop must say what the player does in the first 30 seconds"),
        (lines[3].startswith("Why replay: "),
         "fourth line must say why every run is different"),
        ("  " not in text, "pitch must not contain a double space"),
        (all(line == line.strip() for line in lines),
         "no line may start or end with whitespace"),
        (text == text.strip(), "pitch must not start or end with whitespace"),
    ]
    return [message for passed, message in rules if not passed]


def main(argv):
    faults = problems(PITCH)
    if faults:
        for fault in faults:
            print("invalid pitch: " + fault, file=sys.stderr)
        return 1
    destination = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(PITCH.encode("utf-8"))
    destination.chmod(0o644)
    print(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
