# Run protocol

This is the method, written so you can copy it without copying our machine. It is not a framework — it is a checklist we followed by hand.

## 1. Speed

`speed.py` sends the same 700-token Turkish prompt twice (first pass = cold-ish, second = warm), reads `/metrics` after each call and prints decode tok/s, cache hit rate, PCIe share, RAM blobs and file MB read per request. On llama.cpp only the tok/s and wall clock are available (its `/metrics` is plain text), so Qwen4 speed came from the server log instead.

Why a fixed 700-token prompt: it is long enough to force real prefill and short enough that the model does not spend the whole run in prefill. The number that matters for agent work is decode speed *after* a long context, which this test does not capture — a known gap.

## 2. Hard-5

Five hand-written adversarial questions (two coding, two reasoning, one Turkish accounting/office question), each with a 32K thinking budget and `reasoning_effort: high`. Pass/fail per question by checking the answer against a fixed expected result. Time to completion recorded.

The point of this set is not coverage. It is a tripwire: a model that fails all five will not survive an agent loop, and a model that burns the whole budget without answering is telling you something about its defaults.

## 3. Agentic coding tasks

Nine tasks, each a small real job in a prepared directory, run by a CLI agent harness (the agent gets a shell and a file tree, not a chat):

| ID | What it is |
|---|---|
| k1_debug | find and fix a bug in a warehouse-billing script |
| k2_ozellik | add partial refunds to an order ledger (v1 works, v2 must handle an edge case) |
| k3_cikar | remove a legacy pager channel from a notification-preview tool, keeping the rest of the API |
| k4_algo | implement instant reservations along a maintenance corridor with stated edge cases |
| p1_pcb | repair a four-connector control board against a rule list |
| p2_devre | design a USB-C powered 3.3 V clock generator with expected values |
| d1_parca | build a ribbed wall bracket in OpenSCAD from a dimensioned drawing |
| d2_duzelt | finish a parametric box and screw joint in OpenSCAD without breaking the parameters |
| d3_egpu | design a single-piece card tray for a PSU-top eGPU stand, printable on a 300 mm bed |

Loop: fresh directory → task prompt → agent runs until it stops or 1800 s pass → artifacts collected → scored.

Scoring: an automated checker verifies the concrete artifacts (files, values, constraints), then a reviewing model reads the transcript and the artifacts and can lower the score for process failures (abandoned work, wrong file, missing check). Result is 0–1.0 in 0.05 steps. **Tool steps** are counted from the transcript; that column turned out to matter more than we expected.

If a run hits 1800 s but the artifacts are already complete, it is scored normally and the timeout is recorded in its own column. This is why a 1.0 can appear next to "timeout" in the tables.

## 4. Research task

One real question (car audio adapter dimensions for a 1999 Ford Escort Mk6), run through a Claude Code → local-gateway path with live web access. A separate critic model reads the answer and can reject it with specific objections; the agent must address them or fail. We recorded wall clock, tool calls, number of critic passes, and whether the four key measurements were correct.

This is the test we trust most, because the task has a real answer that can be wrong in a way no checklist catches.

## 5. What is deliberately missing

- Task definitions and the checker code (tied to private directories).
- The prompt templates for the critic.
- Any seed control: temperature 0.6 for speed runs, provider defaults elsewhere.

If you rebuild this, change the tasks to your own domain. The transferable part is the shape: speed → tripwire questions → agentic tasks with tool-step counting → one real task with a critic.
