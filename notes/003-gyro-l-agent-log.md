<p align="center"><img src="../assets/note-003-agent-log.png" alt="The code passed. The intent didn't. Sixteen agent tasks on one RTX 3090, each reviewed. 24 GB Field Notes 003" width="100%"></p>

# The code passed. The intent didn't.
### Gyro-L as an unattended coding agent on one RTX 3090: sixteen tasks, each reviewed by a cloud model

*8 December 2026 · one codebase, one reviewer · A direction, not a measurement.*

*Correction, 8 December 2026: the first version counted 32 findings. Two report findings were added for tasks 15 and 16 (the worker described images that never reached the model as images), so the total is now 34. The design-intent count (24) did not change. Details under "Describing images it cannot see".*

*Correction, 10 December 2026: the first-pass reviews behind this note were softer than blind reviews. On four tasks, a blind re-review of the same outputs found 28 issues where the first pass found 7, and two tasks accepted here came back as a fix round and a partial. Read "8 of 16 accepted" as an upper bound. Details in [Note 004](004-tinfield-compact-3090.md).*

**Result:**
- 8 of 16 tasks were accepted on the first review, 5 of them with no findings at all.
- 24 of the 34 review findings were design-intent misses that passing tests did not catch.
- 652 minutes of agent work, 1,343 model calls, 3,893 lines added, one RTX 3090.

[Note 002](002-gyro-l-3090-windows.md) measured speed. This note measures work.

From 7 December 23:54 to 8 December 17:30, Gyro-L worked through 16 tasks on an unreleased browser game. The game is plain JavaScript with no libraries, and its single files run to several thousand lines. A separate reviewer session wrote every task, checked the result, and either accepted it or wrote a fix round.

"Unattended" means no human worked inside a task. People typed into the worker's chat only to restart it, or to nudge it after an early stop; that happened three times, before the Stop hook described below existed.

**Why split the work this way:** the 3090 does the long reading, editing and test loops. The cloud model spends tokens only on writing tasks and reviewing them. We have not measured the reviewer's token use yet.

## Setup

**Machine and model:** same as Note 002.
- One RTX 3090 24 GB on PCIe x4, 64 GB DDR5, Windows.
- Gyro-L (Qwen3.8-Flash-Next, 50 GiB of weights; experts that do not fit on the card stay in RAM and are computed on the CPU when missed). We use huihui-ai's abliteration, quantized to TQ3_0 by AgentionAI.
- Xolotl engine, MTP spec 3, int8 KV cache, 229,376-token context.
- **Everything below ran with tail skip 7, the lossy profile.**

**Worker:**
- Claude Code desktop app, pointed at the local server through claude-code-router, an Anthropic-compatible local proxy.
- One long chat, not a new chat per task. The harness compacts the chat when it fills.
- No subagents (see Failures).

**Mailbox protocol:**
- The reviewer drops a task file.
- The worker edits the code, runs the tests, and writes a report and a progress file.
- The worker never commits.

**Reviewer:**
- A Claude Opus session in the cloud.
- It reads the diff and runs the tests.
- It loads the game in a browser, sets up the situation through the game state, advances time and watches what happens. For visual tasks it renders the new sprites next to the old ones.
- Then it commits and writes the next task.

**Tasks:**
- Written in Turkish against an English-language codebase.
- Each one states the problem, the constraints, and how the result will be checked. None of them gives step-by-step instructions.
- New features point to a design document the worker reads itself.

**How a review is scored:**
- **Accepted:** committed, and the reviewer moved on. Small notes, if any, were folded into the next task. They still count as findings below.
- **Partly accepted:** committed, but some items came back in a fix round.
- **Fix round needed:** committed as a first version, and a fix task followed.

## By task type

| Type | Tasks | Accepted on first review | Median minutes | Median model calls |
|---|---:|---:|---:|---:|
| New feature | 6 | 0 | 57.5 | 124.5 |
| Fix round | 7 | 5 | 31 | 52 |
| Bug hunt | 1 | 1 | 14 | 32 |
| Visuals (procedural drawing, sound) | 2 | 2 | 31 | 85 |

**Every new feature needed at least one fix round.**
- Five of the six reached an accepted state. Their task chains were 2, 3, 2, 2 and 3 tasks long; visuals for two of them came in separate tasks.
- The sixth feature is in its fix round now.
- Fix rounds passed the first time in 5 of 7 cases; the other 2 were partly accepted.

**Totals:**
- 652 minutes of agent work (10.9 h) inside 17.6 hours of calendar time.
- 1,343 model calls, 3,893 lines added (about 360 per hour of agent work), 15 compactions.

## Every task

Notes on the table:
- A model call is one request through the local gateway.
- Lines added come from the reviewer's commit for that task.
- Task 6 ran before task 5.
- Task 17, the fix round for task 16, was still running at the cutoff and is not included.

| # | Type | Min | Model calls | Context median / max | Edits | Test runs | Compactions | Lines added | Review |
|---:|---|---:|---:|---|---:|---:|---:|---:|---|
| 1 | New feature | 78 | 140 | 109K / 158K | 24 | 34 | 1 | 366 | Fix round needed (4 design intent, 1 report) |
| 2 | Fix round | 17 | 66 | 134K / 153K | 21 | 7 | 0 | 86 | Accepted |
| 3 | New feature | 26 | 46 | 120K / 157K | 5 | 12 | 1 | 378 | Fix round needed (3 design intent) |
| 4 | Fix round | 31 | 38 | 147K / 159K | 10 | 7 | 1 | 170 | Partly accepted (3 design intent) |
| 6 | Fix round | 44 | 54 | 110K / 125K | 11 | 17 | 0 | 69 | Accepted |
| 5 | New feature | 106 | 184 | 123K / 158K | 28 | 15 | 3 | 586 | Fix round needed (5 design intent) |
| 7 | Fix round | 42 | 52 | 137K / 156K | 12 | 12 | 1 | 203 | Accepted (2 design intent notes) |
| 8 | New feature | 105 | 229 | 118K / 165K | 25 | 28 | 3 | 453 | Fix round needed (5 design intent) |
| 9 | Fix round | 31 | 46 | 119K / 132K | 7 | 11 | 0 | 146 | Accepted |
| 10 | Bug hunt | 14 | 32 | 145K / 156K | 5 | 14 | 0 | 140 | Accepted, root cause right |
| 11 | Visuals | 23 | 70 | 101K / 166K | 14 | 10 | 1 | 201 | Accepted (1 balance note) |
| 12 | New feature | 31 | 72 | 144K / 162K | 24 | 21 | 1 | 397 | Fix round needed (1 design intent, 1 balance, 1 code, 1 instructions) |
| 13 | Fix round | 15 | 48 | 79K / 90K | 14 | 9 | 0 | 146 | Partly accepted (1 code) |
| 14 | Fix round | 13 | 57 | 107K / 118K | 11 | 16 | 0 | 123 | Accepted |
| 15 | Visuals | 39 | 100 | 127K / 184K | 18 | 20 | 2 | 86 | Accepted (1 instructions note, 1 report) |
| 16 | New feature | 37 | 109 | 103K / 200K | 23 | 29 | 1 | 343 | Fix round needed (1 code, 1 design intent, 1 report) |

## What the reviewer found

34 findings across 16 reviews, notes included:

| Kind | Count | What it means |
|---|---:|---|
| Design intent | 24 | The code does what the task literally says and its tests pass, but the behaviour is wrong when you play it. |
| Code | 3 | It does not work, or the test checks the wrong case. |
| Balance | 2 | Works as written, but hands the player too much. |
| Instructions | 2 | Protocol slips, for example the progress file written at the end instead of during the task. |
| Report | 3 | A deviation the report did not mention (1), or an observation the worker could not have made (2, see below). |

Examples, without game details:
- An NPC type meant to move with its group and attack now and then stood still and attacked from one spot. Its tests passed.
- A support NPC meant to lead its group to the players picked the building nearest to itself, which led the group away from them.
- A mild status effect made the player immune to a dangerous one for a long stretch of game time.
- A variant's main behaviour worked on free-roaming NPCs but not on scheduled spawns, because the test only covered the free-roaming case.

**Describing images it cannot see.**
- Two tasks with a visual part (15, 16) asked the worker to render its sprites and describe what the picture shows.
- The model family ships a vision encoder, but our serving setup had image input off: the server ran without the projector, and the router marked the model text-only. So when the worker opened a PNG, it reached the model as text: about 120K tokens of noise for one image. This was our setup's fault, not the model's.
- The worker wrote confident descriptions anyway, such as "the new shape reads at a glance in the crowd" (translated from Turkish).
- The reviewer, who did look, found the visuals right. But the claim was not an observation, so we count it as a report finding.
- The task text caused part of this. Visual tasks now say "run the drawing script and give the file path", and image reads are blocked in the worker's settings.

**Our reading:**
- **The mechanics held up.**
  - The reviewer noted that in task 1 it found the existing systems from a task that gave no hints.
  - In the one bug hunt (task 10) it found the root cause on the first try. That is n=1.
  - The test suite and a deterministic world summary passed in every task. But the worker wrote most of those tests, and one code finding (task 16) was a test checking the wrong case.
- **Intent is where it misses.** It struggles to predict what a player will actually do with a mechanic. The reviewer found these misses by playing, not by reading the diff.

## Speed under real agent load

- **Per-request log** (tasks 1–3 and 16; 304 requests with decode timing, out of the 361 model calls in the table):
  - Median decode per task 63.5–72.0 tok/s at 100–200K context.
  - MTP draft acceptance 73–79 %.
- **Server counters, 11:13–17:47** (845 requests; this includes requests between tasks and task 17):
  - 97.9 % of prompt tokens came from the conversation cache.
  - Mean decode 68.1 tok/s; draft acceptance 75.2 %.
- **Agent steps:** a model call took 25 s on average. Counting the tool runs between calls, there was one step every 29 s.
- **GPU board power while generating:** about 325–350 W in spot samples. Energy per task is not measured yet; logging started at 17:47.

## Failures and what fixed them

| Failure | Seen | Fix | After |
|---|---|---|---|
| Announces a step ("Now writing the report.") and ends the turn without doing it | 3 times before the hook went live at 12:37, each nudged by hand | A Stop hook. While a task is open, the turn cannot end, and the hook names the open task. | 11 blocked stops up to 17:30 (10 inside a task, 1 between tasks). Each time, work went on after the hook's single automatic nudge, never two blocks in a row. |
| Opened a subagent. It and the 159K main chat took turns, so every step re-read the whole prompt. | Task 5: 130 s per step, no edits for 30 min | Subagents banned; conversation cache raised from 2 to 4 GB | Mean model call 9–36 s per task afterwards |
| After a compaction, re-discovered its own work | Task 8: 29 min without edits | A progress file after every sub-step, plus a project instruction file that survives compaction | Time from compaction to the next edit: median ~12 min over the 8 compactions before, ~5 min over the 7 after. Indicative only. |
| Desktop-app tool definitions filled every prompt | Every prompt until 13:34 | A deny list in the project settings: 94 → 36 app tools | Tool definitions per prompt 51.7K → 19.8K tokens (app tools 35.4K → 10.8K, built-in 16.3K → 9K) |
| Opened its own PNG renders while image input was off | Task 15 (and task 17, after this note's window) | Image reads denied in the project settings; visual tasks reworded | In task 17, one image took the context from 92K to 220K tokens, compaction failed, and the worker sat idle for 10 minutes. The Stop hook does not fire on API errors. |
| Host disk full | 02:25 | Not the model | — |

## What this does NOT show

- **One codebase, one reviewer.** The reviewer is also a model. It wrote the tasks and shaped them for this worker.
- **No cloud baseline yet.** The same tasks have not been given to a cloud agent.
- **Several things change at once.** The tasks are in Turkish, the weights are abliterated, and the quant is TQ3_0 with tail skip 7. Any of these could explain part of the intent gap, and we have not separated them.
- **Tail skip 7 only.** There is no A/B against tail skip 0 on these tasks.
- **Lines added are the reviewer's commits,** which may include the reviewer's own touch-ups.
- **Per-request speed is missing for tasks 4–15,** because our request logger was off. The server-wide counters above cover only part of the day.
- **Not measured yet:** the reviewer's token use, and energy per task.
- **Before/after numbers in the failure table rest on a handful of events.**

## Next

- The same log every week, with energy per task.
- Tail skip 7 and 0 alternating between tasks, with quality read from the review verdicts.
- Three or four finished tasks replayed by a cloud agent on a branch, to get a baseline.

## Support the people in this report

- **AgentionAI** (Gyro format and the Gyro-L files): [GitHub Sponsors](https://github.com/sponsors/agentionai) · [Buy me a coffee](https://buymeacoffee.com/agentionai)
- **huihui-ai** (the abliteration): [GitHub Sponsors](https://github.com/sponsors/huihui-ai)
- **Indras-Mirror** (Xolotl engine): [GitHub Sponsors](https://github.com/sponsors/Indras-Mirror)
- **Niko1221** (Strata): [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy me a coffee](https://buymeacoffee.com/strataengine)

⧗ The bottleneck moved from tokens to taste.
