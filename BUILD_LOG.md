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
