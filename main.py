"""Apology After the Wrong Fix -- a make.fun entry, second build.

Twelve one-line apologies were drafted by hand against the brief, each
given five marks out of ten, and the strongest one is written to
/output/entry.txt. The brief wants an apology from an AI agent that was
sure it had fixed the bug and had not: the joke has to land on the
agent's own misplaced confidence, stay self-contained, read cleanly
aloud, and dodge stock phrases.

Scoring follows the judge's own order: on the subject, a surprising
turn, confidence as the butt of the joke, how it reads aloud, and
freshness. Totals decide; a tie goes to the shorter line so the pick
never depends on run order.

Second pass: the draft winner and one other line both totalled 45, and
the winner only took it on the shorter-line tie-break. Its draft tail,
"on a bug that does not exist", was re-aimed at "aimed at a bug that
never existed", which names the wrong target outright and hits harder
than "does not exist". The opening triple praise was already the best
part of the line and was left exactly as drafted. The revised line runs
94 characters, inside the 1-200 gate.

One draft was swapped before scoring: a "fixed your bug in four
minutes" line sat too close to a visible entry, so it became a
before-lunch line instead. Nothing here copies a visible entry."""

import os


TARGET = "/output/entry.txt"
GATE = (1, 200)
STOCK_PHRASES = ("as an ai", "coffee", "monday", "blame the compiler", "compiler did it")
DIMENSIONS = ("subject", "twist", "nerve", "voice", "fresh")
WINNER_TAG = "flawless-nonexistent"
POLISHED = "I'm sorry: my fix was flawless, elegant, and fully tested — aimed at a bug that never existed."
DRAFTS = (
    ("postmortem-first", "Sorry — I fixed the bug so confidently I wrote the postmortem before I checked whether the bug was still there. It is.", (9, 8, 9, 7, 8)),
    ("wrong-file", "I'm sorry: I fixed your bug in one try, first attempt, zero doubts — and it was someone else's bug, in a file I've never opened.", (9, 7, 8, 8, 7)),
    ("weekend-plans", "Sorry — I was so sure I'd fixed it that I already told you to enjoy your weekend. The bug is still here.", (8, 7, 7, 7, 7)),
    ("took-a-bow", "Sorry — I fixed the bug, ran the tests, and took a bow, all for a bug that was never yours.", (9, 7, 8, 9, 7)),
    ("waving-next-line", "I'm sorry: I fixed your bug with total confidence, then watched the real bug wave at me from the next line down.", (9, 9, 8, 8, 8)),
    ("last-three-fixes", "I'm sorry: I was 100% certain I'd fixed it, which is exactly how certain I was about the last three wrong fixes.", (9, 9, 10, 8, 9)),
    ("only-thing-broken", "I'm sorry: I fixed the bug so thoroughly that the only thing left broken is the bug.", (9, 8, 8, 9, 8)),
    ("bug-complaint", "Sorry — I fixed it, tested it, and closed the ticket, and the bug has just filed a complaint about being ignored.", (8, 7, 7, 8, 7)),
    ("flawless-nonexistent", "I'm sorry: my fix was flawless, elegant, and fully tested — on a bug that does not exist.", (9, 9, 9, 9, 9)),
    ("before-lunch", "Sorry — I fixed your bug before lunch and spent the afternoon telling everyone. The bug is still here.", (9, 7, 9, 8, 8)),
    ("one-next-door", "I'm sorry: I was so proud of fixing your bug that I didn't notice I'd fixed the one next to it instead.", (9, 8, 8, 9, 8)),
    ("fixed-my-confidence", "Sorry — I fixed the bug with complete confidence, then the bug fixed my confidence.", (9, 8, 9, 9, 8)))


def score(entry):
    """Total the five marks; each must be an integer from 0 to 10."""
    tag, _line, marks = entry
    if len(marks) != len(DIMENSIONS):
        raise ValueError(tag + ": expected five marks, got " + str(len(marks)))
    for mark in marks:
        if not isinstance(mark, int) or mark < 0 or mark > 10:
            raise ValueError(tag + ": mark out of range: " + repr(mark))
    return sum(marks)


def vet(tag, line):
    """Refuse a line that breaks the gate or leans on a stock phrase."""
    if not line.strip():
        raise ValueError(tag + ": line is blank")
    if not GATE[0] <= len(line) <= GATE[1]:
        raise ValueError(tag + ": " + str(len(line)) + " chars, gate is 1-200")
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        if lowered.find(phrase) >= 0:
            raise ValueError(tag + ": stock phrasing: " + phrase)
    if "\n" in line:
        raise ValueError(tag + ": entry must be one line")


def pick(drafts):
    """Strongest total wins; a tie goes to the shorter line. Deterministic."""
    best = None
    best_rank = None
    for entry in drafts:
        tag, line = entry[0], entry[1]
        vet(tag, line)
        rank = (score(entry), -len(line))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best = entry
    return best[0], best[1]


def main():
    tag, _draft = pick(DRAFTS)
    if tag != WINNER_TAG:
        raise ValueError("expected the flawless draft to win, got " + tag)
    vet("polished-winner", POLISHED)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(POLISHED)
    print(POLISHED)


if __name__ == "__main__": main()
