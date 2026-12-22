import json
import random

from content import ANSWERS, HINTS, SOLUTIONS

random.seed(2026)  # change this number to get a different set of 25 problems

# Every AMC 10A/10B/12A/12B exam from 2002 to 2025 (2021 also had Fall exams)
exams = []
for year in range(2002, 2026):
    labels = [str(year)] + (["2021 Fall"] if year == 2021 else [])
    for label in labels:
        for level in (10, 12):
            for version in ("A", "B"):
                exams.append((label, level, version))

# One problem for each position 1..25, each from a random exam,
# so the set runs from easy to hard like a real test.
problems = []
for n in range(1, 26):
    label, level, version = random.choice(exams)
    test = f"{label} AMC {level}{version}"
    pid = f"{label.replace(' ', '')}-{level}{version}-{n}"
    problems.append({
        "id": pid,
        "test": test,
        "number": n,
        "difficulty": round(1 + 4 * (n - 1) / 24, 2),
        "url": "https://artofproblemsolving.com/wiki/index.php/"
               + test.replace(" ", "_") + f"_Problems#Problem_{n}",
        "answer": ANSWERS.get(pid, ""),
        "hint": HINTS.get(pid, ""),
        "solution": SOLUTIONS.get(pid, ""),
    })

with open("problems.json", "w") as f:
    json.dump(problems, f, indent=1)

ids = {p["id"] for p in problems}
missing = [p["id"] for p in problems if not p["answer"]]
stale = [k for d in (ANSWERS, HINTS, SOLUTIONS) for k in d if k not in ids]

print(len(problems), "problems written from", len(exams), "exams")
print(len(problems) - len(missing), "of", len(problems), "have an answer key")
if missing:
    print("missing answers:", ", ".join(missing))
if stale:
    print("WARNING: these ids in content.py are not in the problem set:", ", ".join(sorted(set(stale))))