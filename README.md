# Cusp

**Practice at the edge of what you can solve.**

Cusp is a free, open-source practice tool for AMC 10 and 12 students. It times each problem you attempt, grades your answer, and estimates your level on the AoPS difficulty scale from what you solved, how fast, and whether you used a hint. It then picks the untried problem closest to that level. It runs entirely in your browser: no server, no data collection.

**Live site:** https://2029Grad.github.io/cusp/

> **Status: v1.** Shared with early users, and their feedback is shaping what comes next.

# Screenshots

![Your level, the problem graph, and the next problem](screenshots/level.png)

![A timed attempt with answer buttons, hint, and solution](screenshots/practice.png)

# Why this exists

Most AMC prep is "do a past test, check the answers, repeat." That treats every problem as equally useful, but a problem that is far too easy or far too hard teaches you little. Cusp estimates your level from your own results and suggests problems near the edge of what you can solve.

# How it works

1. Cusp shows an **Up next** problem, picked to match your current level.
2. You press **Start**. The problem appears and a timer begins.
3. You choose A to E (one answer), or press **Hint** or **Solution** if you need them.
4. Your level updates, the graph shows how far the attempt moved it, and the next problem is picked.

# Features

- [x] Timed attempts: the app measures your time, you do not type it
- [x] A to E answer buttons graded against an answer key
- [x] Hint and Solution buttons, recorded automatically
- [x] Level estimate on the AoPS difficulty scale (Rasch maximum likelihood)
- [x] Graph of every problem by difficulty, with your level marked and a dashed line showing where it was before your last attempt
- [x] "Up next" suggestion that updates after every attempt
- [x] Checkmarks for solved and missed problems
- [x] Confirmation when you save, and Undo when you delete
- [x] Learning trend after 10 attempts
- [x] CSV export of your attempts
- [x] Local accounts, so several people can share one browser
- [X] Problem images shown in the app
- [ ] AIME problems
- [ ] More problems in the pool
- [ ] Difficulty and scoring constants calibrated from user data
- [ ] Accounts that sync across devices (needs a server)

# How a timed attempt works

- The problem appears only after you press **Start**, and the problem list is locked until you answer.
- The timer starts when the problem appears and cannot be paused or reset. It uses the real clock, so closing the tab or refreshing does not stop it, and signing back in resumes the same attempt.
- You get **one answer**. A to E is graded automatically against the answer key.
- **Hint** shows a short hint I wrote. Pressing it is recorded as "small hint" and cannot be undone for that attempt.
- **Solution** shows a short solution I wrote. It ends the attempt and counts as not solved.
- After you answer, the solution appears so you can review.

Nothing about the result, the time, or the hints is typed in by the user, so none of it can be misreported through the interface. See Limitations for what this does not protect against.

# How the level estimate works

**Difficulty.** Each problem gets an AoPS difficulty rating from the [AoPS Wiki's Competition ratings](https://artofproblemsolving.com/wiki/index.php/AoPS_Wiki:Competition_ratings), which rates groups of problems on a 1 to 10 scale. The ratings differ by exam, so I use these bands and interpolate by problem number within each band:

|  Exam  | Problems | AoPS rating |
|--------|----------|-------------|
| AMC 10 |   1-10   |    1 to 2   |
| AMC 10 |   11-20  |  1.5 to 2.5 |
| AMC 10 |   21-25  |   2.5 to 4  |
| AMC 12 |   1-10   |    1 to 2   |
| AMC 12 |   11-20  |  2.5 to 3.5 |
| AMC 12 |   21-25  |    3 to 5   |

**Model.** The estimate uses a Rasch model, a simple item response theory model, with your level on the same scale as the ratings:

`P(solve) = 1 / (1 + exp(-(level - rating)))`

Your level is the value that makes your results most likely. It starts at 2.5, a weak prior keeps the estimate finite after a single result, and attempts older than two weeks count progressively less (the weight halves every 14 days).

**Scoring.** Each attempt is scored from 0 to 1 instead of right or wrong:

|                     Attempt                     |           Score           |
|-------------------------------------------------|---------------------------|
|                   Wrong answer                  |             0             |
|                 Solution viewed                 | 0 (counted as not solved) |
| Correct, no hint, at or under the expected time |            1.00           |
|      Correct, no hint, 2x the expected time     |            0.85           |
|           Correct, no hint, very slow           |        about 0.70         |
|           Correct after using the hint          |      the above x 0.5      |

The expected time is 1.5 minutes per rating point, about 3 minutes on an average AMC 10 problem (75 minutes for 25 problems). Attempts logged before timing existed have no time and get no speed adjustment.

**Up next.** The suggestion is the untried problem whose rating is closest to your level.

**The graph.** Each dot is a problem placed by its AoPS rating. Your level is the yellow line, and the shaded band is within half a point of it. After an attempt moves your level, a dashed line marks where it was before. Dots near your level swell and brighten. All animation turns off if your system is set to reduce motion.

**Trend.** After 10 attempts, Cusp compares your level from the later half of your attempts with the earlier half. Above +0.3 is labeled improving, below -0.3 dropping, and in between steady.

# Accounts and privacy

Accounts live in your browser on one computer. There is no server and nothing is sent anywhere. Passwords are hashed (PBKDF2 with SHA-256 and a random salt), and each account's attempts are stored under its own key. Closing the tab signs you out.

This separates people who share a computer. It is **not** real security: the attempts are stored unencrypted in the browser, anyone with access to that browser can read them, accounts do not sync to other browsers or devices, and a forgotten password cannot be recovered. Sign-in needs `https` or `localhost`. Use Export CSV to keep a copy of your data. The CSV has one row per attempt: date, problem ID, test, number, AoPS rating, solved, minutes, and hints.

# About the problem data

- `problems.json` holds the 25 problems: IDs, test names, numbers, and links to the Art of Problem Solving wiki.
- `content.json` holds the answer letter for each problem, plus a hint and a short solution that I wrote in my own words. Answer letters are facts, checked against the AoPS answer keys.
- Problem statements and images are shown.

# Limitations

- **The data lives on the user's computer.** The interface does not let you misreport time, hints, or results, but someone who edits their browser storage, or looks a problem up elsewhere while the timer runs, can still cheat. Fully tamper-proof timing and grading would need a server, which would also mean storing other students' data.
- AoPS says its ratings are estimates that can be off by up to 2 levels for individual problems. These ratings come from position in the test, not from measurements of each problem.
- The bands overlap, so a later problem can have a lower rating than an earlier one (AMC 10 #10 is rated 2.0, and #11 is rated 1.5).
- Treating one rating point as one step of the model's scale is an assumption, not a fitted value.
- The pool is 25 problems, so you can run out.
- The scoring constants (expected time, the slow-solve discount, hint credit, the 14-day half-life) are assumptions, not fitted values.
- A fast solve can be recall, and a slow one can be an interruption, so time is a noisy signal.
- The trend is very rough below about 20 attempts.
- AMC 10 and 12 share some problems, so you may occasionally see the same problem twice.
- Data does not sync between browsers or devices.

## Run it locally

```
py -m http.server 8000
```

Then open `http://localhost:8000`. Opening `index.html` by double-clicking will not work, because the page loads its data files.

To add or change answers, hints, and solutions, edit `content.json` and refresh. Run `py check_content.py` to catch typos. It reports any problem missing an answer, a hint, or a solution, and points to the line of any JSON syntax error.

To choose a different random set of 25 problems, change the seed in `make_problems.py`, run `py make_problems.py`, and update `content.json` to match the new IDs.

## Project files

|        File        |                           Purpose                           |
|--------------------|-------------------------------------------------------------|
|    `index.html`    |                           The app                           |
|   `problems.json`  |      The 25 problems: IDs, test names, numbers, links       |
|   `content.json`   |             Answer letters, hints, and solutions            |
| `make_problems.py` |      Generates `problems.json` (random draw, seed 2026)     |
| `check_content.py` | Checks `content.json` for missing entries and syntax errors |
|   `screenshots/`   |                 Images used in this README                  |
|   `BUILD_LOG.md`   |      Dated log of design decisions and what I learned       |

# Feedback so far

Early users asked for the app to time attempts itself, to show problems inside the app, to give answer buttons with a hint and a solution, and to make misreporting impossible. The timer, the buttons, and automatic hint and result recording are built. Showing problems in the app is waiting on permission, and the limits of tamper-proofing are described above. Found a bug or have an idea? Open an issue on this repo.

# Related research

Cusp is the practice tool behind a research project on how one learner can find out whether AI helps them learn, using as few problems as possible: [n-of-1-ai-learning](https://github.com/2029Grad/n-of-1-ai-learning). It shares the same Rasch skill estimator.

# Disclaimer

Cusp is an independent project. It is not affiliated with or endorsed by the Mathematical Association of America. AMC is a registered trademark of the Mathematical Association of America.

# Author

Built by Pratham Prasanna, sophomore at Bellarmine College Prep, as part of independent work on adaptive experimentation for AI-assisted learning.