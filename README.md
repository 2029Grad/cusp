# AMC Adaptive Practice

A free, open-source practice tracker for AMC and AIME students. Log your attempts on AMC 10 and 12 problems, and (soon) get a skill estimate and a suggestion for the next problem. It runs in your browser: no account, no server, no data collection.

**Live site:** https://2029Grad.github.io/amc-adaptive/

> **Status: v0, in active development.** The checklist below shows what works today.

# Why this exists

Most AMC/AIME prep is "do a past test, check the answers, repeat." That treats every problem as equally useful, but a problem that is far too easy or far too hard teaches you little. This tool is being built to estimate your skill from your own results and pick problems near the edge of what you can solve.

# Features

- [x] Live page on GitHub Pages
- [x] Problem list: 25 problems drawn at random from AMC 10A/10B/12A/12B exams, 2002-2025 (IDs and links only)
- [x] Attempt log saved in your browser, with delete buttons
- [ ] Skill estimate (Rasch maximum likelihood)
- [ ] "Suggest next problem" button
- [ ] CSV export of your attempts
- [ ] AIME problems
- [ ] Difficulty calibrated from user data

# How to use it

1. Open the live site.
2. Pick a problem from the list and click "Open on AoPS". The link goes to that test's problem page, which shows problem statements only, with no solutions.
3. Solve it, then log whether you solved it, how many minutes it took, and what help you used.
4. Your history appears below the form. Use Delete to remove an attempt.

# How the skill estimate will work

The plan is a Rasch model, a simple item response theory model. The probability that you solve a problem is 1 / (1 + exp(-(skill - difficulty))). Your skill estimate will be the value that makes your logged results most likely, and the tool will suggest the unattempted problem whose difficulty is closest to that estimate.

Difficulty is currently a rough 1 to 5 rating based on a problem's position in its test. Calibrating difficulty from real user data is a planned improvement.

# Privacy

Your attempts are stored in your browser's local storage on your own device. Nothing is sent anywhere, and there is no account. Clearing your browser data erases your history.

# About the problem data

This repo stores only problem IDs (for example `2005-12B-1`), links to the Art of Problem Solving wiki, and my difficulty ratings. It does not reproduce problem text, which is copyrighted by the Mathematical Association of America. Problem statements live on the AoPS wiki.

# Limitations

AMC 10 and 12 share some problems, so you may occasionally see the same problem twice. The problem list is currently 25 problems and not every exam.

# Project files

|        File        |                        Purpose                       |
|--------------------|------------------------------------------------------|
|    `index.html`    |                        The app                       |
|  `problems.json`   |  The 25 problems: IDs, links, and difficulty ratings |
| `make_problems.py` |  Generates `problems.json` (random draw, seed 2026)  |
|   `BUILD_LOG.md`   |   Dated log of design decisions and what I learned   |

# Feedback

Found a bug or have an idea? Open an issue on this repo.

# Author

Built by Pratham Prasanna, sophomore at Bellarmine College Prep, as part of independent work on adaptive experimentation for AI-assisted learning.
