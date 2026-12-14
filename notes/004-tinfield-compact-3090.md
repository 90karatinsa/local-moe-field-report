<p align="center"><img src="../assets/note-004-tinfield.png" alt="107 tokens a second, and it still stopped halfway. Tinfield-1 Compact as a local coding agent on one RTX 3090. 24 GB Field Notes 004" width="100%"></p>

# 107 tokens a second, and it still stopped halfway
### Tinfield-1 Compact as a local coding agent on one RTX 3090: speed, twelve blind reviews, five reasons runs ended early, and 27 things that cost us time

*10 December 2026 · small n, one codebase · A direction, not a measurement.*

*Correction, 10 December 2026: the first version said the release has no MTP head. The Compact GGUF has none, but the BF16 release does, and its 31 MTP tensors match Flash-Next's byte for byte in our samples. Changed: the speed section, "What would help the model makers", item 10 and the caveats.*

**Result:**
- Decode median 107 tok/s over 957 requests during the agent runs, at up to 187K tokens of context, with an MTP head. Without it: about 85.
- In 12 blind reviews against Gyro-L and Sonnet, the Tinfield version ranked above Gyro-L in 9 and above Sonnet in 2. The order moved between rounds, including for the same task.
- Runs that ended early had five different causes. Two were ours (a dropped tunnel that our gateway mishandled, and our gateway's health probe), one was a model habit, one is rare and model-side, and one we could not explain.

[Note 002](002-gyro-l-3090-windows.md) made one big MoE fast on this card. [Note 003](003-gyro-l-agent-log.md) used it for work. This note repeats the exercise with a second model, [Tinfield-1 Compact](https://huggingface.co/badtheorylabs/Tinfield-1-Compact-GGUF), and tries to say what a model maker or a fine-tuner could change to make it easier.

The work is the same kind as in Note 003: tasks on an unreleased browser game, a plain JavaScript codebase with several thousand lines per file, written as task files by a separate session. Each result was then reviewed blind by an Opus subagent that did not know which model wrote which version, ran the tests itself, and reverted each fix to see whether the test noticed.

## Setup

**Machine:** same as Notes 002 and 003.
- One RTX 3090 24 GB on OCuLink (PCIe 4.0 x4, 6.7 GB/s measured), i5-14500HX, 64 GB DDR5, Windows.

**Model:**
- `tinfield-1-compact-IQ2XXS-0000{1..6}-of-00006.gguf`, unchanged: 77.4 GB, gate/up experts IQ2_XXS and down experts IQ4_NL (2.88 bits per expert weight on average), 177B parameters of which 51B are the n-gram (PLE) table.
- The model card reports benchmark results for BF16 only and says quantized builds were not evaluated. The Compact files carry a KL of 0.287 against Q8_0 (the authors' figure).

**Engine:**
- Xolotl build of Strata (engine 0.1.54), the same binary we use for Gyro-L.
- KV int8, 229,376-token context, 9 CPU pool workers, 100 MiB VRAM reserve, 4 GB conversation cache.
- Expert arena of 40.4 GiB in RAM. At 229,376 context the VRAM holds 7,918 expert slots (13.0 GiB).
- Draft: MTP head with `--spec 3 --spec-min-p 0.5` and the draft vocabulary extended with Turkish-letter tokens (as in Note 002).
- `STRATA_ROUTE_TAIL_SKIP=7` in all agent runs below. The speed table for MTP on and off ran without it.

**Getting it to open took four attempts**, and each stop was a different missing piece:
1. The engine assumed an AVX-512 pack, and this CPU has none. A pack has to be built first.
2. Pack preparation asked for `--compat-bf16` (387 Q8_0 tensors become BF16). The pack is 1.49 GB.
3. The native pack then wanted `--spec` of at least 2.
4. The verifier then wanted an expert profile for the VRAM expert tier. None exists for Tinfield, so we used the Flash-Next profile. It opened.

**Agent harness, reviewers, tasks:** as in Note 003 (Claude Code desktop through claude-code-router, a mailbox of task files, tasks written in Turkish for an English codebase, nothing committed by the worker). Two additions: our own gateway sits between the router and the server, and from 10 December a Stop hook is active (see below).

## Speed

### Decode, MTP on and off (tail skip off, KV int8, 65K context)

| Test | No MTP | MTP, Flash-Next head |
|---|---:|---:|
| Short (700 tokens) | 80.5 | 111.5 |
| Long, 3 × 2,500 tokens | 84.6 | 120.3 |
| Long Turkish, 3 × 2,500 tokens | 90.4 | 124.8 |
| Ten Turkish prompts, server counters | 81.3 | 111.1 |
| Draft acceptance, ten prompts | 63.6 % (n-gram only) | 74.7 % |
| Prefill, short prompt | 196.8 | 178.4 |

- **The head is Flash-Next's, and so is Tinfield's own.** The Compact GGUF has no MTP tensors, so we used the Flash-Next head that Gyro-L uses. The full BF16 release of Tinfield-1 does carry 31 `mtp.*` tensors. We compared them with Flash-Next's (small tensors whole, large ones in three 1 MB slices) and all 31 matched byte for byte, so the head was not retrained with the model. It loaded without a shape error and gave +37 % decode on the ten prompts (+40–44 % on the long runs). A head trained on Tinfield's own hidden states would probably accept more drafts. We did not test one.
- Same-day reference: Gyro-L with MTP and tail skip 7 decoded 84.6 on the same kind of test, so Compact without MTP is about level with Gyro-L, and Compact with MTP is clearly above it.
- Blind read of ten Turkish answers (Sonnet as reader, labels shuffled): MTP on gave 22 language errors against 21 with MTP off. Gyro-L gave 21. MTP did not visibly change quality.

### Under agent load

Server log from the days of the agent runs: 1,050 requests over 8 server starts (9 December 19:56 to 10 December 12:35). The 957 with at least 100 generated tokens:

| Requests | n | Median tok/s | Range |
|---|---:|---:|---|
| All, at least 100 tokens generated | 957 | 107.3 (mean 108.1) | 70.2–171.5 |
| Prompt of 50K tokens or more | 789 | 106.1 | 70.2–146.6 |
| Prompt of 80–130K tokens | 357 | 105.5 | 73.2–135.0 |
| Prompt under 20K tokens | 17 | 123.2 | 84.4–171.5 |

- Draft acceptance 80.4 % (weighted by drafts offered). Expert-cache hit rate: median 85.8 %, range 60.8–97.8 %.
- 95.7 % of prompt tokens came from the conversation cache. Fresh reads of 20K tokens or more ran at a median of 1,485 tok/s (n=39).
- The longest prompt served was 187,142 tokens.
- For comparison, Gyro-L in Note 003 ran at a median of 63.5–72.0 tok/s per task (mean 68.1 on the server counters). Different days and different tasks, so read it as the size of the gap, not as an A/B.
- **Caveats:** this log mixes real agent requests with our test requests and with the comparison runs that had raw-output logging switched on (we do not count speed from those). We have not separated them.

### Tail skip and long context

We opened the same profile at three context sizes and fed one 111.8K-token prompt followed by a 400-token answer. One sample each.

| Max context | Expert slots (VRAM) | Prefill, 111.8K tokens | Decode after it |
|---|---|---:|---:|
| 131,072, tail skip 0 | 8,791 (14.5 GiB) | 1,599 tok/s | 80.7 |
| 131,072, tail skip 7 | 8,791 (14.5 GiB) | 1,597 tok/s | 91.4 |
| 196,608, tail skip 7 | 8,208 (13.5 GiB) | 1,548 tok/s | 95.3 |
| 229,376, tail skip 7 | 7,918 (13.0 GiB) | 1,526 tok/s | 87.3 |

- Tail skip on three 2,500-token generations at 131K: 116.9 (skip 0) against 122.8 (skip 7), about +5 %. We did not measure KL or task quality of tail skip on Tinfield.
- **At 229,376 context the card is full.** Strata prints that only 130 MiB of VRAM is free and warns that the driver can page GPU memory when that happens. We ran with a 100 MiB reserve and did not see it.
- We did not run a needle test on Tinfield at long context. The 187K figure only says the server accepted and answered such requests.

## Quality against Sonnet and Gyro-L

### Reasoning and tools

Five hard reasoning problems, medium effort:

| Setup | Result | Time |
|---|---|---|
| Tinfield, no tools | 2/5 | 17 min |
| Gyro-L, no tools | 2/5 and 2/5 | |
| Tinfield, sandboxed Python tool | 4/5 and 4/5 | 20.7 and 12.6 min |
| Gyro-L, same tool, 5 runs | 24/25 | 24–36 min |

- Both slips in the Tinfield tool runs: a time-zone offset applied the wrong way, and one run that never called the tool and wrote the code straight away.
- **Tool-call failures:** in the first Tinfield tool run 8 of 35 steps failed, and 6 of the 8 were the model renaming a non-English argument name (a Turkish word for "code") to the English one. Gyro-L's failures in the same setup were crashing code. In the second Tinfield run, with the previous steps' thinking sent back to the model, there were none in 14 steps. Single runs.
- A 34-item comprehension check (instructions in Turkish, 20 plain and 14 tool-call items, scored automatically, the language of the answer not scored): Tinfield with MTP 33, 34 and 34 of 34; Gyro-L 33 and 34. The check saturates. It does not separate the two.

### Blind reviews of the agent tasks

Four tasks from the game codebase (task 03 a new feature, 10 a bug hunt, 12 a new feature, 14 a fix round). Each version was reviewed blind by an Opus subagent. The order is best first. Several rounds reviewed the same Tinfield artifact again, so the 12 reviews are not independent.

| Round | Task | Order | Tinfield place |
|---|---|---|---|
| 1 | 03 | Sonnet > Tinfield > Gyro-L | 2 of 3 |
| 2 | 03 (same Tinfield version as round 1) | Sonnet > Gyro-L, thinking sent back > Gyro-L > Tinfield | 4 of 4 |
| 3 | 03 | Sonnet > Tinfield > Gyro-L > Signal-2 M | 2 of 4 |
| 4 | 03 (same versions as round 3, second reviewer) | same order | 2 of 4 |
| 5 | 10 | Sonnet > Tinfield > Gyro-L (new) > Gyro-L (old) | 2 of 4 |
| 6 | 12 (no final report in the folder) | Sonnet > Tinfield > Gyro-L | 2 of 3 |
| 7 | 03 | Sonnet > Gyro-L > Tinfield | 3 of 3 |
| 8 | 12 | Tinfield > Sonnet > Gyro-L | 1 of 3 |
| 9 | 14 | Sonnet > Tinfield > Gyro-L | 2 of 3 |
| 10 | 03, with hook and with hook plus give-back | Sonnet > Gyro-L > Tinfield+give-back > Tinfield+hook | 3 and 4 of 4 |
| 11 | 10, same two Tinfield variants | Sonnet > Tinfield+give-back > Tinfield+hook > Gyro-L | 2 and 3 of 4 |
| 12 | 14, same two Tinfield variants | Tinfield+give-back > Tinfield+hook > Sonnet > Gyro-L | 1 and 2 of 4 |

- Counting each review once, Tinfield was above Gyro-L in 9 of 12 and above Sonnet in 2 of 12. Both Tinfield variants of rounds 10–12 fall on the same side of Gyro-L within each round.
- **The order is not stable.** Task 03 put Tinfield second, fourth, second, second, third and third or fourth; the same Tinfield artifact was second of three in round 1 and last of four in round 2, with a different field. Task 12 put it second in one round and first in another, on different Tinfield versions.
- Verdict counts from all blind reviews in the run ledger up to round 9 (repeats counted separately):

| Model | Reviews | Accepted | Partly accepted | Fix round needed | Findings per review (median, range) |
|---|---:|---:|---:|---:|---|
| Sonnet | 15 | 12 | 1 | 2 | 3 (1–5) |
| Tinfield Compact | 9 | 1 | 3 | 5 | 6 (4–8) |
| Gyro-L | 19 | 0 | 9 | 10 | 6 (3–10) |
| Signal-2 M | 4 | 0 | 0 | 4 | 5–8 |

Findings are counts, not weights. The three kinds that recur for Tinfield, in the reviewers' words: state not restored after a save and load, duplicate IDs, and units that spawn inside a building or end up stuck in one.

### What the hook and the give-back changed (round 10–12)

The hook (next section) plus a checklist file the worker has to fill in, plus a check that the new tests fail when the fix is reverted, plus one read of the diff by Sonnet that returned a list of five items for one more turn:

- Task 14: the give-back turn closed the leaks the reviewer had listed (a status indicator, a dialogue line, a recovery rule). That version came first, ahead of the hook-only version and ahead of Sonnet.
- Task 10: only the test improved. The code did not change.
- Task 03: the version with the give-back was better than the one without, and both still missed a team multiplier, the composition and the save/load case.
- **False statements in the worker's own report remained** and neither the hook nor the revert check catches them. Examples from task 10: one report said the pre-fix code passes in a fresh world (measured: it leaves 8 members stuck); another said a test broke when a change was removed (measured: it still passed). In task 03 the reviewer found three report statements that misdescribed the design document.

## Why runs stopped halfway

We looked at the early endings first, because "it did not finish" was what hid the rest.

| What we saw | Count | Cause | What fixed it |
|---|---|---|---|
| Turn ends on an announcement ("Now I'll write the test file:") with no tool call | Once in the ledger (a run that ended on a colon); not seen again with logging on | **Not the parser.** In the raw dump of 374 requests across tasks 03, 10 and 14, the opening and closing `<tool_call>` tags never disagreed, and large calls arrived whole (long thinking followed by a Write of several thousand tokens). The original event has no raw dump, so its cause is unknown. | Stop hook: while a report or checklist is incomplete, or the last paragraph announces an action, the turn cannot end (at most 5 blocks). |
| Empty turn, model-side | 1 of 373 requests | The model ended inside its thinking and never wrote `</think>` (334 tokens, all thinking). The trigger was a short harness reminder arriving as the last user message, which the model repeated and stopped on. | Nothing needed: Claude Code counted the turn as empty and asked again, and the model carried on. |
| Empty turn, transport | 1 | The SSH tunnel between Mac and the server dropped mid-stream. The server had finished a thinking block plus a valid Bash call (3,945 tokens). Our gateway closed the truncated stream with a normal end marker, the client read it as end of turn, and the call was lost. | The gateway no longer emits a finish chunk for a stream that ended without `[DONE]`. It cuts the connection with an error and logs it. Live since 10 December 10:28. |
| "Running the tests in the background, I'll report when done," then the turn ends | 6 | A habit. Harmless in an interactive session, fatal in a one-shot `-p` run where the process exits. | A pattern in the Stop hook. Replayed on 18 real turns without a tool call, it blocked 10 of 10 waiting turns and let 8 genuine endings through. |
| Gateway turned a request away while the model's own process held the GPU | 1 (a run that ended after 22 minutes) | Our health probe blipped, the gateway concluded "memory full", and the gateway's error text was taken as the final answer. | The gateway now waits up to 120 s for the model to come back and probes again. |

- In the final comparison the hook blocked 4 endings (1 in task 10, 3 in task 14), all for empty checklist cells or a missing report. It did not need the announcement or waiting patterns in that run.
- **Lesson for anyone putting a proxy between a client and a server:** check what your proxy does with a stream that ends without `[DONE]`.
- **Not every early stop is the model.** Two of the five rows are ours.

## What would help the model makers

- **Keep the MTP head in the GGUF builds, and retrain it with the model.** The BF16 release carries a head, but in our samples it is byte-identical to Flash-Next's, and the Compact GGUF drops it. Flash-Next's head still worked (acceptance about 75 %, +37 % decode). A head trained on the fine-tuned model is the cheapest speed gain we know of for this family.
- **Ship an expert-usage profile.** The engine would not start the draft-less native pack without one. We used another model's, and the cache hit rate was a median 85.8 % with a long tail down to 61 %. How much a Tinfield profile adds, we have not measured.
- **Say when the PLE table is unchanged from the base model.** In three sampled 2 MB ranges, the PLE table of the Q8_0 release was byte-identical to Flash-Next's Q8_0 table. If that holds for the whole table, the card could say so, and people who already hold the base table would not need to download 54 GB again. Three samples only.
- **Endings without `</think>`.** Once in 373 requests, after a short system reminder. Easy to miss if the harness retries.
- **Non-English tool argument names.** 6 of 8 failed calls in one tool run. It followed English schemas well.
- **Mid-answer language drift.** With Turkish prompts, answers sometimes slid into English. We have not counted how often.

## What cost us time, so it doesn't cost you

Each item below cost us hours or a rerun. Where we timed it, we say how long; where we did not, we say "unknown". One machine, one RTX 3090, one codebase.

### Engine and gateway

**1. A dropped tunnel looked like a finished answer.** Runs ended with no final message and the harness called them done. Our SSH tunnel had dropped mid-stream and our gateway passed the truncated stream on as a normal end. About 3 hours from the cut to the patch, plus the earlier runs it had already spoiled. *Shortcut: if you proxy a streaming API, treat "stream ended without `[DONE]`" as an error, not as a finish.*

**2. Our health gate blamed the GPU for its own blip.** The gateway refused a request with "GPU memory full" while the memory belonged to the model server itself, and the harness took the error text as the final answer. About an hour to find, plus one 22-minute run of 88 requests. *Shortcut: when a gate says the GPU is full, look at who holds the memory before freeing anything.*

**3. Expert slots in VRAM shrink as the context grows.** 8,791 slots at 131K context, 7,918 at 229K. In our single samples prefill fell about 5 % across that range and decode showed no clean trend. *Shortcut: open the context you actually use; every extra 32K costs expert slots.*

**4. Tail skip is lossy and we did not measure how much.** About +5 % on 3 × 2,500 tokens, inside the run-to-run spread (112–126 tok/s). *Shortcut: do not credit tail skip with speed unless you measure it over long generations, and measure quality too.*

**5. llama.cpp: `-ngl` and `-ot` switch off `--fit`, and the overflow goes to shared GPU memory.** A model that should fit ran at 7.8 tok/s with a "paging GPU memory" warning. `--n-cpu-moe` fixed it for MoE models. *Shortcut: if tok/s is a tenth of what you expect, check for spill before blaming the model.*

### Model files and cards

**6. Four attempts to open the model** (see Setup). Each stop was a requirement nobody had written down, and each error said little. *Shortcut, for this model on this engine: build a pack with `--compat-bf16`, run `--spec 3`, supply an expert profile from the start.*

**7. A 404 that was only a model name.** The name the harness sent did not match the gateway's registry. Minutes each time. *Shortcut: on a 404 from a local gateway, compare the exact model string before touching the server.*

**8. Requantizing to 3 bits has a trap.** `ffn_down_exps` rows are 640 wide (and the PLE table 160), which does not divide into the 256-wide super-blocks of K-quants and IQ2/IQ3. Those tensors quietly fall back to Q8_0. Down experts need a 32-block type (IQ4_NL, Q4_0) or Q2_0. We planned this route and did not run it. *Shortcut: run `llama-quantize --dry-run` and check tensor widths against the block size before planning a quant.*

**9. The PLE table may be the base model's.** In three sampled 2 MB ranges, the Q8_0 release's PLE table matched Flash-Next's byte for byte. Three samples are not proof, but they were enough for us to plan disk space around it. *Shortcut: before downloading a sibling model, hash a few regions of its big tables against the one you have.*

**10. The Compact GGUF has no MTP head.** The BF16 release has one, identical to Flash-Next's in our samples, so using Flash-Next's head loses nothing. We extended the draft vocabulary with Turkish-letter tokens, as in Note 002. With tail skip off, 3 × 2,500 generated tokens: 84.6 tok/s without the head and 120.3 with it. Under agent load, with tail skip 7, the median was 107. *Shortcut: before concluding a GGUF has no draft head, look for `mtp.*` in the BF16 index, and check whether it was retrained before expecting more from it.*

**11. The model card reports BF16 only.** The authors say the quantized builds were not evaluated; Compact carries a KL of 0.287 against Q8_0. Nothing on the card tells you how the quant behaves as an agent. *Shortcut: treat card benchmarks as an upper bound and plan your own agent test.*

### Harness and agents

**12. In one-shot mode, "I'll wait in the background" kills the job.** The model says it is waiting for a background job and ends the turn; in `claude -p` there is no next turn, the process exits and the job dies with it. *Shortcut: in one-shot runs, never background anything you need the result of; a Stop hook pattern catches the habit.*

**13. "It stopped halfway" had five causes.** Counting them as one hid the two that were ours. See the table above. *Shortcut: log why a run ended before deciding the model is lazy.*

**14. Context metadata and compaction.** The window the harness believes must sit below what the server really holds, or compaction fires late. In one long session a compaction loop restarted the work again and again; a shorter standing instruction that survives compaction fixed it. *Shortcut: set the harness window below the server's real limit and keep standing instructions short.*

**15. 119 tool definitions on every request.** The desktop harness sent 119 tools; we prune them to 15 at the gateway. We did not time the saving. *Shortcut: prune tools you never use at the proxy, and keep the list stable so the prefix cache holds.*

**16. `claude -p` from inside a hook cannot authenticate.** We wanted a hook to call a second model for review; the nested process had no credentials and failed every time. *Shortcut: run the review as a normal subagent turn instead.*

**17. Auto permission mode can hand off to a built-in safety check.** Once, with a local model behind the router, the desktop app showed a card saying Auto mode had switched to its built-in safety check, which sends extra requests to the vendor. We pressed Stop. *Shortcut: for a fully local setup, pick a permission mode explicitly instead of Auto.*

**18. `unrecognized_model` is a warning, not a stop.** One of our own notes blamed it for a stopped run; it was not the cause. *Shortcut: ignore it unless the run fails for another reason.*

**19. Turkish argument names and English drift.** The model renamed a Turkish tool argument to its English word (6 of 8 failed calls in one run), and Turkish answers sometimes slid into English. Our gateway now adds one line to the system prompt ("answer in the user's language"); we did not measure its effect. *Shortcut: keep tool schemas in English and state the reply language in the system prompt.*

### Measuring

**20. We chased a parser bug that was not there (about 3.5 hours).** Hypothesis: the harness mis-parsed tool calls. Raw token dump of 374 requests over three runs: 0 mismatches. The real causes were items 1 and 2. *Shortcut: dump a day of raw ids first; your hypothesis is probably wrong.*

**21. Short generations lie about speed.** Short requests are dominated by prefill, and runs with raw-id logging on are not comparable. The engine has no `/detokenize`, so text cannot be recovered from long dumps. *Shortcut: quote speed from 2,500+ token generations with debug logging off.*

**22. Harness counters mislead.** `num_turns` is unreliable when the process ends early, and `outputTokens` is cumulative along a chain of calls. The router's menu-bar speed estimates tokens from characters: on one Tinfield run it showed 0.72× the real count. *Shortcut: take tokens and time from the server log.*

**23. One blind review cannot be trusted.** Across 12 reviews the order moved between rounds, including for the same task and the same files. *Shortcut: never rank from one review; repeat, and read the findings, not the order.*

**24. A speed gain that did not repeat.** Sending the model's thinking back showed −32 % time on Gyro-L in run 1; run 2 of the same arm took 26 and 27 minutes against 36. The spread within one arm was larger than between arms. *Shortcut: if two runs of the same setting differ by 30 %, you have measured noise.*

**25. The effort setting barely moved anything.** Gyro-L, five hard problems, two runs each: medium and low both 2/5, 20–21 against 18–19 minutes, 3–6 % fewer tokens. *Shortcut: check token counts before spending an afternoon on the effort slider.*

### Windows

**26. Driver resets look like a model hang.** On 9 December the display driver reset (event 153) nine times between 18:48 and 20:01 under load; both llama.cpp and Strata froze with the GPU at 100 % and the CPU idle, which we first took for a cache or draft problem. Two runs lost. *Shortcut: when a Windows box freezes under load, read the System event log for `nvlddmkm` before debugging software.*

**27. OCuLink x4 is a ceiling.** 6.6–6.7 GB/s measured on PCIe 4.0 x4. Anything streamed over the link, including expert reads during prefill, runs at that rate. *Shortcut: budget about 6.7 GB/s and expect agent prefill to be slower than on a full x16 slot.*

## What our gateway and hooks do

Between the harness and the model sit a gateway on the Mac (one script) and two Stop hooks.

| Tool | Why we built it | Measured effect | Limit |
|---|---|---|---|
| Thinking send-back | The harness does not return the model's reasoning to the history; the chat template expects it. | Tool run on five hard problems: failed calls 8 of 35 → 0 of 14. The speed gain did not repeat (item 24). | One run. Adds context, so it is capped by a character budget. |
| Tool pruning | 119 tool definitions on every request. | 119 → 15 on the desktop harness. | Time saving not measured; a pruned tool is unavailable. |
| Claim auditor | Catch the model's claims about its own work. | 60 of 60 unit tests. On 12 findings from blind reviews: 2 caught by plain matching, 3 only with a rule round, 7 missed. 15.3 ms median. | Misses most claims. |
| Stream-cut handling | Item 1. | Live since 10 December. | Detects the cut, cannot resume the run. |
| Memory-full wait | Item 2. | Waits up to 120 s for the model before refusing. | Hides a real full-memory state for up to two minutes. |
| Night Stop hook | A worker announced a step and stopped, ending the overnight loop. | Blocks stopping while the protocol says keep going; capped, with a manual off switch. | Looks at the protocol, not at the work. |
| Comparison Stop hook | Runs ended with no report or an unfilled checklist. | Blocks a missing report, an empty checklist cell, an announcement with no tool call, and background waiting; at most 5 blocks. | Does not catch false claims in the report. |
| Revert check | A test that still passes with the fix reverted proves nothing. | Run per piece of a change. | Only as good as the tests. |
| Final read + one give-back turn | A second model (Sonnet) reads the diff and returns a short list for one more turn. | Rounds 10–12: the give-back version ranked above the hook-only version on all three tasks. | One review per task, n = 3; costs a review turn. |

## A short note on Nanbeige 4.3 33B

Our impression, not a measurement: it is very slow, but its thinking suggests it grasps the problem. We did not have the patience to test it properly.

What we measured (llama.cpp, IQ4_XS, one 3090): 32.2 tok/s at 16.8K context, 24.3 at 33K; one long run of 26,420 tokens averaged 17.3 tok/s before the connection dropped. Of the 34-item Turkish comprehension check, 21 items finished and 9 were correct (plain 8 of 20, tool 1 of 14). One item thought for 16,000 tokens and returned no answer. Not run: the rest of the check, the hard problems, the agent tasks. Do not read 9 of 34 as a score for the model.

## Caveats

- **A correction that applies to Note 003.** The first-pass reviews behind Note 003 were softer than blind reviews. On four tasks, the first pass found 7 issues in Gyro-L's work and the blind re-review of the same outputs found 28. Two tasks that were accepted in the first pass came back as a fix round and a partial. Read Note 003's "8 of 16 accepted" as an upper bound.
- **Small n, repeated reviews.** The same Tinfield artifact appears in more than one review (rounds 1–2 and 3–4). Sonnet and Gyro-L runs also differ in setup: Sonnet started every task with a clean context, Gyro-L worked in one long chat, and some Tinfield runs were chained inside one session.
- **The reviewer is also a model.** Opus subagents, blind to which model wrote which version, one codebase, tasks written in Turkish.
- **We describe our setup, not the release.** The weights are 2.88-bit, the MTP head is Flash-Next's (the same as the one in the BF16 release), the expert profile is borrowed, and tail skip was 7 in the agent runs. All agent runs used a small control vector of our own on top of the release weights; we have not separated its effect. We did not measure the quality cost of tail skip on Tinfield.
- **Speed log is mixed** (agent requests, tests, instrumented runs). Per-task speed is not separated.
- **Long-context accuracy was not measured.**
- **Hard problems and the comprehension check are tiny.** Five problems; a 34-item check that both models nearly max out.
- **Not measured:** energy per task, cost of the reviewers.

## Next

- A Tinfield-specific expert profile, to see what the cache hit rate gains.
- Tail skip 0 and 7 alternating between tasks, quality from the blind reviews.
- The same tasks once more with the hook and the give-back on all models, so the field is level.

## Support the people in this report

- **badtheorylabs** (Tinfield-1 and the Compact GGUF): [Hugging Face](https://huggingface.co/badtheorylabs)
- **AgentionAI** (Gyro format and the Gyro-L files): [GitHub Sponsors](https://github.com/sponsors/agentionai) · [Buy me a coffee](https://buymeacoffee.com/agentionai)
- **Indras-Mirror** (Xolotl engine): [GitHub Sponsors](https://github.com/sponsors/Indras-Mirror)
- **Niko1221** (Strata): [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy me a coffee](https://buymeacoffee.com/strataengine)

⧗ The hard part moved from speed to finishing.
