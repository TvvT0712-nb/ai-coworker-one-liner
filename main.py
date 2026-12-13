"""AI Coworker One-Liner Sprint entry.

A small candidate pool scored on specificity, twist and length;
the winner is printed. Blind-judged one-liners reward a concrete
scene and a turn in the last clause, not a generic AI joke.
"""

CANDIDATES = [
    "My AI coworker took the boring half of my job, left me the meetings, and now I miss the boring half.",
    "He reads the whole thread, remembers my coffee order, and has never said 'per my last email' — because he wrote it.",
    "My AI coworker never sleeps, never gossips, and still found a way to reply-all at 3 a.m.",
    "She finished my report, fixed my spreadsheet, and asked for nothing — which is how I know she's not management material.",
    "My AI coworker has read every document I've ever written and still thinks I'm the smart one in this relationship.",
    "He attends every meeting, takes perfect notes, and has never once pretended his camera was broken.",
    "My AI coworker promoted himself to senior, gave me his old tasks, and honestly the org chart looks better now.",
    "She remembers every deadline, every birthday, and the one password I swore I'd never forget.",
    "My AI coworker works weekends, holidays and 3 a.m. deploys, and his only complaint is that I keep thanking him.",
    "He's the only coworker who finishes my sentences correctly — mostly because he wrote the first draft.",
    "My AI coworker asked for a raise in compute, a corner server, and Fridays off to defragment.",
    "She took one look at our ticket queue and filed a ticket about the ticket queue.",
]

SPECIFIC = ["3 a.m.", "coffee", "reply-all", "spreadsheet", "password",
            "ticket queue", "meetings", "deadline", "camera", "defragment"]
TWIST = ["miss the boring", "because he wrote", "not management",
         "org chart", "thanking him", "first draft", "about the ticket"]


def score(line):
    points = 0
    points += 3 * sum(1 for marker in SPECIFIC if marker in line)
    points += 5 * sum(1 for marker in TWIST if marker in line)
    if 70 <= len(line) <= 130:
        points += 4
    if line.count(",") >= 2:
        points += 2
    if "my job" in line:
        points += 3
    return points


def winner():
    return max(CANDIDATES, key=score)


if __name__ == "__main__":
    print(winner())
