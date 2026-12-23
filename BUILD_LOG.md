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
**What was harder than expected:** Changing the UI to what was appealing to my peers and other viewing the project.
**Known limitations:** Difficulty comes from a problem's position in its test, not from real data. The pool is only 25 problems. The time constants (expected time, the 0.3 slow-solve discount, the 0.5 small-hint credit, the 14-day half-life) are my assumptions, not fitted values. Time is a noisy signal because a fast solve can be recall and a slow one can be an interruption. The learning trend is very rough below about 20 attempts.
**Possible research follow-up:** Test in my simulator whether adding response time improves skill-estimate accuracy over correctness alone.
**Next:** README polish, bug fixes, CSV export, then sending the tool to 10 real users.

# Nov 27, 2026 
**What I did:** Replaced my own position-based difficulty with the AoPS Wiki's published Competition ratings, redesigned the interface, and added confirmations. The level estimate now lives on the AoPS scale, the suggestion updates after every attempt instead of waiting for a button, solved and missed problems get checkmarks, saving shows a confirmation, and deleting shows Undo instead of a confirm popup. The new graph places every problem by AoPS rating, marks my level, and shows a dashed line where it was before the last attempt.
**Why:** My earlier difficulty was a straight line from problem 1 to problem 25, which I made up. AoPS rates AMC 10 and AMC 12 problems differently by position, so using their bands is more honest and lets the app say what a level means.
**How the difficulty works:** I take AoPS's band for each exam and problem range (AMC 10: 1-10 is 1 to 2, 11-20 is 1.5 to 2.5, 21-25 is 2.5 to 4; AMC 12: 1-10 is 1 to 2, 11-20 is 2.5 to 3.5, 21-25 is 3 to 5) and interpolate by problem number within the band. Skill is on the same scale, so a level of 3.0 means I solve problems rated about 3 half the time. Expected time is 1.5 minutes per rating point.
**What surprised me:** [one real thing. A candidate: AoPS's bands overlap, so AMC 10 #11 can be rated lower than #10.]
**Design decisions:** I replaced browser confirm popups with Undo, because confirming every delete is slow and Undo is safer. I kept the learning trend and CSV export, and the CSV now has the AoPS rating instead of my old difficulty. I looked for per-problem community ratings and found that LIVE by Po-Shen Loh publishes Elo-style ratings from real attempts, but I found no public data or API, so I did not use them.
**Known limitations:** The AoPS page says its ratings can be off by up to 2 levels for individual problems, and mine are by position, not per problem. Treating one rating point as one step of the model's scale is an assumption I have not fitted. The pool is still 25 problems. The scoring constants are still my assumptions.
**Next:** Send the tool to 10 real users and collect feedback. 

# Nov 29, 2026
**What I did:** Renamed the project from "AMC Adaptive Practice" to Cusp, added the tagline "Practice at the edge of what you can solve," restyled the interface with a dot-matrix look, added local accounts, and made the level graph animate.
**Why the rename:** The old name was descriptive and contained "AMC," which the Mathematical Association of America holds as a registered trademark. A product name with it could suggest an affiliation. Other AMC practice apps (AMC Math, AMC Prep, AMCraft) also use generic names, so a distinct name stands out. "Cusp" is a calculus word for a point where a curve turns sharply, and "on the cusp" means about to cross a threshold, which is what the tool does: it picks problems at the edge of what I can solve. I added a note that the project is independent of the MAA.
**Design:** The level is now a dot-matrix readout in yellow, which is the one bright element, on a faint dotted grid. The dots echo the dots on the graph. On the graph, the level line springs past its new position and settles, a yellow trail grows from where my level was to where it is now, my level label counts up to the new number, and dots near my level swell and brighten while far ones dim. All of it turns off if the computer is set to reduce motion.
**Accounts:** I added sign-in so that data is tied to a name and a password. Accounts live in the browser on one computer, so they do not sync to other browsers or devices. Passwords are hashed with PBKDF2 (SHA-256, 150,000 iterations) with a random salt, and each account's attempts are stored under its own key. The session is kept in sessionStorage, so closing the tab signs out. Attempts I had logged before accounts existed move into the first account created.
**What this is not:** It is not real security. The attempts are stored unencrypted in the browser, so anyone with access to this computer and browser can read them, and there is no way to reset a forgotten password. It separates users on a shared computer, and nothing more. Real accounts that sync would need a server and a database, which would also mean storing other students' data, many of them minors, so I decided not to build that yet.
**Known limitations:** Sign-in needs https or localhost, because the browser's crypto API is not available otherwise. The pool is still 25 problems. The AoPS ratings are by position, not per problem, and the scoring constants are still my assumptions.
**Next:** Update the README for the new name, then send the tool to 10 real users and collect feedback.

# Dec 21, 2026
**What I did:** Changed the entire way in which questions are displayed. Added all the screenshots for the 25 problems and made hints and solutions for 5 of them. The way you answer is now through a button and it times you instead of asking for the time. There are some bugs however regarding where the program gets the hints and solutions from.
**Next:**Add the hints and solutions for the remaining 20 problems and put in the other feedback. Fix the bug and make the program take the hints and solutions directly from content.py instead of having to manually put it into problems.json.

# Dec 22, 2026
**What I did:** Fixed the content.py bug. Instead of reading from problems.json, it reads from content.json. Updated index.html and make_problems.py to reflect this. Added 16 more problems with their hints and solutions. Only 4 left.
**Next:**Add the hints and solutions for the remaining 4 problems. Work on the remaining peer feedback.

# Dec 22, 2026 (Part 2)
**What I did:**Finished the hints and solutions for all 25 problems in content.json. Updated the README.
**Next:**Work on the remaining peer feedback.