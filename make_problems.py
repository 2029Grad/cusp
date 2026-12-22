import json
import random

random.seed(2026)

exams = []
for year in range(2002, 2026):
    labels = [str(year)] + (["2021 Fall"] if year == 2021 else [])
    for label in labels:
        for level in (10, 12):
            for version in ("A", "B"):
                exams.append((label, level, version))
problems = []
for n in range(1, 26):
    label, level, version = random.choice(exams)
    test = f"{label} AMC {level}{version}"
    problems.append({
        "id": f"{label.replace(' ', '')}-{level}{version}-{n}",
        "test": test,
        "number": n,
        "difficulty": round(1 + 4 * (n - 1) / 24, 2),
        "url": "https://artofproblemsolving.com/wiki/index.php/"
               + test.replace(" ", "_") + f"_Problems#Problem_{n}",
    })
with open("problems.json", "w") as f:
    json.dump(problems, f, indent=1)
print(len(problems), "problems written from", len(exams), "exams")