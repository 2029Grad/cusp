#Build Log

#Nov 8, 2026
**What I did:** Created the repo and deployed a skeleton page on GitHub Pages.
**Why I'm building this:** AMC/AIME students have no tool that adapts problem choice to their current skill.
**Next:** Problem list and attempt log form (Nov 14).

Wasn't able to do it on Nov 14 so moved it to Nov 26

#Nov 26, 2026 
**What I did:** Added a list of 25 AMC problems and an attempt log. The 25 problems are drawn at random from every AMC 10A/10B/12A/12B exam from 2002 to 2025, one for each position 1-25, using a fixed random seed so the list is reproducible. The log records whether I solved each problem, minutes spent, and how much help I used, and it saves in the browser. History rows can be deleted.
**What surprised me:** AoPS shows the full solution directly below each problem on its individual problem pages, so opening a link spoiled the answer. I switched the links to each test's Problems page, which has only the problem statements, and made the link open in a small popup window so less of the page is visible.
**Design decisions:** Attempts are stored in localStorage, so no data leaves the user's device and no account is needed. The repo stores only problem IDs, links, and a rough difficulty from 1 to 5 based on the problem's position in the test. It never stores problem text, which the MAA owns.
**Known limitations:** Difficulty comes from position, not real data. AMC 10 and 12 share some problems, so the same problem can appear twice. I haven't checked every link by hand.
**Next:** Skill estimate and next-problem button (Nov 26?).

# Nov 26, 2026 (part 2)
**What I did:** Ported my Rasch estimator and closest-difficulty selection rule from Python to JavaScript, so the app now estimates my skill from the attempt log and suggests the next problem. The suggested problem is also preselected in the log form. I then extended the estimator beyond solved/not solved: each attempt is scored from 0 to 1 using correctness, time taken versus an expected time, and hints used. The app also shows a rough learning trend.
**How the estimate works:** Skill is found by maximum likelihood on a grid from -4 to 4, using P(solve) = 1 / (1 + exp(-(skill - difficulty))). Difficulty (1 to 5) maps to -2 to 2, so a skill of 0 matches the middle problem. Expected time for a problem is its difficulty rating in minutes, since the contest gives 75 minutes for 25 problems (3 minutes on average) and the ratings also average 3. A solve at or under expected time scores 1.0, 2x slower scores 0.85, and very slow scores about 0.70. A small hint halves the score, seeing the full solution makes it 0, and a miss is 0. A blank time field means no speed adjustment. Recent attempts count more (weight halves every 14 days). A weak Normal(0, 1.5^2) prior keeps the estimate finite after one right or wrong answer. The learning trend is the skill estimated from the later half of attempts minus the earlier half, shown after 10 attempts.
**Verification:** I checked the JavaScript estimator against my Python version on the same set of attempts, and both gave the same estimate (-0.48). I also tested that solving the same 12 problems at 3x the expected time lowers the estimate (1.48 at expected pace, 0.40 at 3x slower), that fast solves of easy problems raise the suggested difficulty, and that misses lower it.
**Design decisions:** I changed the minutes field from a default of 10 to blank, because a default would feed the estimator a fake time on every attempt. Seeing help counts as partial or no credit because it means I did not solve the problem independently.
**What was harder than expected:** [edit this to something true for you. A candidate: deciding how much a slow solve should count. Any weight I chose is an assumption, so I made the constants easy to change and wrote down that they are uncalibrated.]
**Known limitations:** Difficulty comes from a problem's position in its test, not from real data. The pool is only 25 problems. The time constants (expected time, the 0.3 slow-solve discount, the 0.5 small-hint credit, the 14-day half-life) are my assumptions, not fitted values. Time is a noisy signal because a fast solve can be recall and a slow one can be an interruption. The learning trend is very rough below about 20 attempts.
**Possible research follow-up:** Test in my simulator whether adding response time improves skill-estimate accuracy over correctness alone.
**Next:** README polish, bug fixes, CSV export, then sending the tool to 10 real users.