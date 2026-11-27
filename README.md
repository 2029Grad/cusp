# AMC Adaptive Practice

A free, open-source practice tracker for AMC and AIME students. Log your attempts on AMC 10 and 12 problems, get a skill estimate that accounts for how hard each problem was and how long it took you, and get a suggestion for the next problem. It runs in your browser: no account, no server, no data collection.

**Live site:** https://2029Grad.github.io/amc-adaptive/

> **Status: v0, in active development.** The checklist below shows what works today.

# Why this exists

Most AMC/AIME prep is "do a past test, check the answers, repeat." That treats every problem as equally useful, but a problem that is far too easy or far too hard teaches you little. This tool estimates your skill from your own results and suggests problems near the edge of what you can solve.

# Features

- [x] Live page on GitHub Pages
- [x] Problem list: 25 problems drawn at random from AMC 10A/10B/12A/12B exams, 2002-2025 (IDs and links only)
- [x] Attempt log saved in your browser, with delete buttons
- [x] Skill estimate (Rasch maximum likelihood) using difficulty, time taken, and hints used
- [x] "Suggest next problem" button
- [x] Rough learning trend (after 10 attempts)
- [ ] CSV export of your attempts
- [ ] AIME problems
- [ ] More problems in the pool
- [ ] Difficulty and scoring constants calibrated from user data

# How to use it

1. Open the live site.
2. Pick a problem from the list and click "Open on AoPS". The link goes to that test's problem page, which shows problem statements only, with no solutions, in a small window.
3. Solve it, then log whether you solved it, how many minutes it took (leave it blank if you did not time it), and what help you used.
4. Click "Suggest next problem" to see your estimated skill and a problem near your current level. It is preselected in the form, ready to log.
5. Your history appears below the form. Use Delete to remove an attempt.

# How the skill estimate works

The estimate uses a Rasch model, a simple item response theory model. The probability that you solve a problem is

`P(solve) = 1 / (1 + exp(-(skill - difficulty)))`

Problem difficulty is a rough 1 to 5 rating based on the problem's position in its test, mapped to -2 to 2. A skill of 0 matches the middle problem (#13), +2 the hardest (#25), and -2 the easiest (#1). Your skill estimate is the value that makes your logged results most likely.

Each attempt is scored from 0 to 1 instead of right or wrong:

|                     Attempt                     |        Score       |
|-------------------------------------------------|--------------------|
|                      Miss                       |          0         |
| Solved, no hints, at or under the expected time |         1.00       |
|      Solved, no hints, 2x the expected time     |         0.85       |
|           Solved, no hints, very slow           |      about 0.70    |
|             Solved with a small hint            |   the above x 0.5  |
|      Solved after seeing the full solution      |          0         |
|             Solved, time left blank             | no time adjustment |

The expected time for a problem is its difficulty rating in minutes. The contest gives 75 minutes for 25 problems, which is 3 minutes on average, and the 1 to 5 ratings also average 3.

Recent attempts count more: an attempt's weight halves every 14 days, so the estimate follows your growth. A weak prior keeps the estimate finite after a single right or wrong answer. The suggestion is the unattempted problem whose difficulty is closest to your estimate.

After 10 attempts, the tool also shows a rough learning trend: your skill estimated from the later half of your attempts minus the earlier half. Above +0.3 is labeled improving, below -0.3 dropping, and in between steady.

# Privacy

Your attempts are stored in your browser's local storage on your own device. Nothing is sent anywhere, and there is no account. Clearing your browser data erases your history.

# About the problem data

This repo stores only problem IDs (for example `2005-12B-1`), links to the Art of Problem Solving wiki, and my difficulty ratings. It does not reproduce problem text, which is copyrighted by the Mathematical Association of America. Problem statements live on the AoPS wiki.

# Limitations

- Difficulty comes from a problem's position in its test, not from real data.
- The pool is 25 problems, so you can run out. Not every exam is included.
- The scoring constants (expected time, the slow-solve discount, hint credit, the 14-day half-life) are assumptions, not fitted values.
- Time is a noisy signal: a fast solve can be recall, and a slow one can be an interruption.
- The learning trend is very rough below about 20 attempts.
- AMC 10 and 12 share some problems, so you may occasionally see the same problem twice.
- Your history lives in one browser on one device and does not sync.

# Project files

|        File        |                       Purpose                       |
|--------------------|-----------------------------------------------------|
|    `index.html`    |                       The app                       |
|  `problems.json`   | The 25 problems: IDs, links, and difficulty ratings |
| `make_problems.py` |  Generates `problems.json` (random draw, seed 2026) |
|   `BUILD_LOG.md`   |   Dated log of design decisions and what I learned  |

# Feedback

Found a bug or have an idea? Open an issue on this repo.

# Author

Built by Pratham Prasanna, sophomore at Bellarmine College Prep, as part of independent work on adaptive experimentation for AI-assisted learning.
