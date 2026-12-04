---
slug: hook-a-che-punto
title: “Where are we?” always gets a readable answer
area: automazioni
where_it_runs: PC
level: basic
cost: €0. Five minutes.
package: pacchetti/hook-a-che-punto/
status: I use it every day
---
# “Where are we?” always gets a readable answer

**The problem.** After a long job I ask “where are we?” and may get a session diary, filenames and acronyms. The information may be there, but I still have to reconstruct what is finished and what needs me.

**How I solved it.** A hook detects status and clarification requests in Italian and English. It adds a fixed answer shape: what is done, what is missing, the next step, and what is needed from me. It asks for plain words and no unexplained acronyms. If I want, I point it to my own status file, such as `TASK.md`; it reads no private board.

**Why this way.** The same four questions work for one change and for a week of work. Separating what is missing from the next step keeps the answer from becoming a directionless list. “What is needed from you” tells me immediately whether work is truly blocked.

**When you need it.** If you resume long sessions, work in several sittings, or sometimes cannot follow a technical answer.

**When you DON'T need it.** If every job is short and its status is already obvious. The hook improves the format, but it does not make an old status file reliable: Claude must say when something is unverified.

**How to get it.** Copy the script and configuration. The status file is optional. Instructions: [package guide](../../pacchetti/hook-a-che-punto/LEGGIMI.md).
