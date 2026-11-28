# AMC Adaptive Practice

A free, open-source practice tracker for AMC and AIME students. Log each AMC 10 or 12 problem you try, and the tool estimates your level on the AoPS difficulty scale from what you solved, how fast, and how much help you used. It then picks the untried problem closest to that level. It runs in your browser: no account, no server, no data collection. All your data stays on your device.

**Live site:** https://2029Grad.github.io/amc-adaptive/

> **Status: v0, in active development.** The checklist below shows what works today.

# Screenshots

![Your level, the problem graph, and the next problem](screenshots/problem.png)

![Logging an attempt and the problem set](screenshots/log.png)

# Why this exists

Most AMC/AIME prep is "do a past test, check the answers, repeat." That treats every problem as equally useful, but a problem that is far too easy or far too hard teaches you little. This tool estimates your level from your own results and suggests problems near the edge of what you can solve.

# Features

- [x] Live page on GitHub Pages
- [x] Problem set: 25 problems drawn at random from AMC 10A/10B/12A/12B exams, 2002-2025 (IDs and links only)
- [x] Difficulty from the AoPS Wiki's Competition ratings, by exam and problem number
- [x] Level estimate on the AoPS scale (Rasch maximum likelihood) using time taken and hints used
- [x] Graph of every problem by difficulty with your level marked, and a dashed line showing where it was before your last attempt
- [x] "Up next" suggestion that updates after every attempt
- [x] Checkmarks for solved and missed problems
- [x] Confirmation when you save, and Undo when you delete
- [x] Rough learning trend (after 10 attempts)
- [x] CSV export of your attempts
- [ ] AIME problems
- [ ] More problems in the pool
- [ ] Difficulty and scoring constants calibrated from user data

# How to use it

1. Open the live site and read your starting level (2.5).
2. Click "Open on AoPS" under "Up next", or pick any problem. The link goes to that test's problem page, which shows problem statements only, with no solutions, in a small window.
3. Solve it, then log whether you solved it, how many minutes it took (leave it blank if you did not time it), and what help you used.
4. Your level updates and the next problem is picked. The graph shows how far the last attempt moved your level.
5. Use Delete to remove an attempt (Undo appears for a few seconds), or Export CSV to download a copy of everything you logged.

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

Your level is the value that makes your logged results most likely. A weak prior centered on 2.5 keeps the estimate finite after a single right or wrong answer, and attempts older than two weeks count progressively less (the weight halves every 14 days).

**Scoring.** Each attempt is scored from 0 to 1 instead of right or wrong:

|                     Attempt                     |        Score       |
|-------------------------------------------------|--------------------|
|                      Miss                       |          0         |
| Solved, no hints, at or under the expected time |         1.00       |
|      Solved, no hints, 2x the expected time     |         0.85       |
|           Solved, no hints, very slow           |      about 0.70    |
|             Solved with a small hint            |   the above x 0.5  |
|      Solved after seeing the full solution      |          0         |
|             Solved, time left blank             | no time adjustment |

The expected time is 1.5 minutes per rating point, which gives about 3 minutes on an average AMC 10 problem (75 minutes for 25 problems).

**Up next.** The suggestion is the unattempted problem whose rating is closest to your level.

**The graph.** Each dot is a problem placed by its AoPS rating. Your level is the yellow line, and the shaded band is within half a point of it. When your last attempt moved your level, a dashed line marks where it was before.

**Trend.** After 10 attempts, the tool shows your level from the later half of your attempts minus the earlier half. Above +0.3 is labeled improving, below -0.3 dropping, and in between steady.

# Privacy

Your attempts are stored in your browser's local storage on your own device. Nothing is sent anywhere, and there is no account. Clearing your browser data erases your history, so use Export CSV if you want to keep a copy. The CSV has one row per attempt: date, problem ID, test, number, AoPS rating, solved, minutes, and hints.

# About the problem data

This repo stores only problem IDs (for example `2005-12B-1`) and links to the Art of Problem Solving wiki. Difficulty is computed in the app from the AoPS Wiki's published ratings. The repo does not reproduce problem text, which is copyrighted by the Mathematical Association of America. Problem statements live on the AoPS wiki.

# Limitations

- AoPS says its ratings are estimates and averages that can be off by up to 2 levels for individual problems. These ratings are by position in the test, not measured for each problem.
- The bands overlap, so a later problem can have a lower rating than an earlier one (for example, AMC 10 #10 is rated 2.0 and #11 is rated 1.5).
- Treating one AoPS rating point as one step of the model's scale is an assumption, not a fitted value.
- The pool is 25 problems, so you can run out. Not every exam is included.
- The scoring constants (expected time, the slow-solve discount, hint credit, the 14-day half-life) are assumptions, not fitted values.
- Time is a noisy signal: a fast solve can be recall, and a slow one can be an interruption.
- The learning trend is very rough below about 20 attempts.
- AMC 10 and 12 share some problems, so you may occasionally see the same problem twice.
- Your history lives in one browser on one device and does not sync. Export CSV to back it up.
- Per-problem difficulty ratings from real attempts exist elsewhere, but I could not find a public source I can use, so this tool does not use them.

# Project files

|        File        |                        Purpose                        |
|--------------------|-------------------------------------------------------|
|    `index.html`    |                        The app                        |
|   `problems.json`  | The 25 problems: IDs, test names, numbers, and links  |
| `make_problems.py` |   Generates `problems.json` (random draw, seed 2026)  |
|   `screenshots/`   |               Images used in this README              |
|   `BUILD_LOG.md`   |    Dated log of design decisions and what I learned   |

# Feedback

Found a bug or have an idea? Open an issue on this repo.

# Author

Built by Pratham Prasanna, sophomore at Bellarmine College Prep, as part of independent work on adaptive experimentation for AI-assisted learning.
