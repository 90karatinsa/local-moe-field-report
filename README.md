<p align="center"><img src="assets/banner.png" alt="Tasks per hour, not tokens per second — 24 GB Field Notes 001" width="100%"></p>

# Tasks per hour, not tokens per second
### A single-GPU field report on four open-weight MoE builds used as daily coding agents

> **Note 010 (26 Dec 2026):** [Hy4.1-flash on one RTX 3090 and 64 GB of RAM: 27 tok/s on short prompts, 21 in coding sessions, 40 of 42 checks on a feature and 18 of 25 on a bug fix](notes/010-hy4.1-flash-3090.md). A 220B model with 12B active, as a 100.5 GB file (IQ3_XXS), on Linux with llama.cpp: 53 GiB of experts in RAM and the Engram table on the SSD. One run per task; the untouched code already passes 17 of the 25. What went wrong, what held up, and how far small repairs to copies of its code raised the score.
>
> **Note 009 (21 Dec 2026):** [Selected local builds, and whose work they stand on: Qwen, Mistral with NVIDIA, DeepSeek, Meta](notes/009-open-weights-credits.md). A lookup table of ten builds from the first report and Notes 002–008: base model, builder, engine, one observed result and one failure each, with the note to read before quoting. Eight rows stand on Qwen bases, one on Mistral 5 Nano Preview (pretrained with NVIDIA), one on DeepSeek-V4.1-Flash; no Llama model is measured. Then credits and support links for the people who made these builds run on one 24 GB card. No new measurements.
>
> **Note 008 (20 Dec 2026):** [Mistral 5 Nano Preview on one RTX 3090: 704 tok/s raw prefill without the MoE cache, then 41 and 36 of 42 on one task](notes/008-mistral5-nano-3090.md). A 95B-A7B MXFP4 model (49.72 GiB on disk) runs on one 24 GB card with most of its experts in CPU RAM: at 131K context (the model card lists 1M), with `-ncmoe 28 -lm none` and no MoE cache, it read a 34.7K-token prompt at 704 tok/s and answered at 38 tok/s. In our single-tool tests the chat template inside the GGUF returned no structured tool calls; llama.cpp PR #35028's own template did. Two runs of the stock weights scored 41 and 36 of 42 on Task 03 and 21 and 18 of 25 on Task 10; run 2 repeated the save bug Qwen4 Gyro-L made in Note 007.
>
> **Note 007 (15 Dec 2026):** [Qwen4 Gyro-L on one RTX 3090: 212 tok/s at 53.6K tokens, then 34 and 8 of 42 on one task](notes/007-qwen4-gyro-l-3090.md). On the same replay Qwen4 Gyro-L answered 1.9× to 2.9× faster than Flash-Next Gyro-L and read the agent prompt 4.5× as fast. On two coding runs it passed 34 and 8 of 42 checks, and both patches passed their own tests. A Turkish LoRA won 6 of 10 blind pairs. On the 20K needle test, the planted line appeared in both base answers and in none of three LoRA answers.
>
> **Note 006 (14 Dec 2026):** [Gyro-L on one RTX 3090: 65 → 81 tok/s from three settings](notes/006-gyro-l-three-settings.md). We had capped Xolotl's CPU expert pool at nine workers. Three existing settings, no code changes, took warm follow-ups in a 48K-token conversation from 65 to 81 tok/s. With a 255K prompt, one of them made the total time longer.
>
> **Note 005 (12 Dec 2026):** [Six local coding setups, and the bug Tinfield could see when asked](notes/005-six-coding-setups-one-battery.md). Six models on one coding battery: none beat Tinfield-1 Compact on both tasks, Tinfield's own artifacts scored 33, 36 and 39 on Task 03, and system-prompt rules did not visibly move it.
>
> **Note 004 (10 Dec 2026):** [107 tokens a second, and it still stopped halfway](notes/004-tinfield-compact-3090.md). Tinfield-1 Compact as a local coding agent on one RTX 3090: 107 tok/s median, 12 blind reviews, five reasons runs ended early.
>
> **Note 003 (8 Dec 2026):** [The code passed. The intent didn't.](notes/003-gyro-l-agent-log.md) Gyro-L as an unattended coding agent on one RTX 3090: 16 real tasks, each reviewed; 8 accepted on the first review, 24 of 34 findings were design intent.
>
> **Note 002 (8 Dec 2026):** [50 GiB of weights, one 24 GB card](notes/002-gyro-l-3090-windows.md). Gyro-L on one RTX 3090 under Windows, 15 → 83 tok/s, one change at a time.

**Date:** 2026-12-04 · **Hardware:** one RTX 3090 (24 GB), Windows · **Engines:** Strata 0.1.70, llama.cpp b12974
**Author:** Bora, a solo homelab user. No funding, no affiliation with the model authors.
**Disclosure:** I did not train or quantize these models. Signal-2 is published by [agentionai](https://huggingface.co/agentionai); Qwen4-35B-A3B is unsloth's quant. I installed them on my own machine, ran them, and wrote down what happened — one user's report, not an official evaluation.

---

## Why this exists

We run open-weight MoE models locally, every day, for real work: coding tasks, research, and Turkish-language office work. Over a few days we compared four builds on the same box and kept notes. This is that notebook, cleaned up.

I am publishing it because field reports are one of the few things a small open-model effort can point to when it argues that its models are useful — and worth funding. A vendor table is marketing; a messy single-GPU log with the caveats left in is at least evidence. This one is one user's report from one machine, which is weaker than a controlled study — so the raw logs are included and anyone can rerun the cells.

**It is not a benchmark paper.** Every cell below is n=1. Read it as a direction, not a measurement.

---

## What we ran

| Alias | Base / build | Quant | On disk | Notes |
|---|---|---|---|---|
| **Signal-2 large** | Signal-2 (Qwen3.8-Flash-Next fine-tune), Gyro-M | TQ2_0 | 35 GiB | experts 29.9 GiB, 44.8% of VRAM |
| **Signal-2 small** | Signal-2, Gyro-S | TQ1_0 | 28.6 GiB | experts 24.0 GiB, refusal-removal vector ON |
| **Gyro-S v3** | Qwen3.8-Flash-Next (base model, not Signal-2), Gyro-S | TQ1_0 | 27.6 GiB | refusal-removal vector ON |
| **Qwen4-35B-A3B** | Qwen4-35B-A3B, unsloth UD-IQ4_XS | IQ4_XS | 22.5 GB | llama.cpp, MTP on |

All four ran on the same Windows laptop, on a single RTX 3090 (24 GB). The laptop's internal RTX 4060 was present but left out of the comparison. Context window: 131,072 tokens for all four.

The Gyro-S v3 row is the plain [Qwen3.8-Flash-Next Gyro-S](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF) build, not a Signal-2 build; an earlier version of this table said "Signal-2, Gyro-S v3" and the model's author corrected it. Thanks for the catch.

Note the memory trick: neither Signal-2 build fits in 24 GB of VRAM. They run because the engine keeps most experts in RAM and streams them into the GPU cache — 35 GiB and 28.6 GiB models, 22.4 GB of VRAM in use. That is the setup this report is about: a 24 GB card plus system RAM, not a 48 GB card. Weights: [agentionai/Signal-2-Flash-Next-Gyro-GGUF](https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF).

Two engines were used, and this matters: the first three ran on Strata 0.1.70, Qwen4 on llama.cpp b12974. **Cross-engine speed numbers are indicative only**; cross-model quality numbers are more comparable because the prompts, scoring and time limits were identical.

---

## How we measured

Four different tests, because "is this model good" is four different questions:

1. **Speed** — the same short Turkish prompt with a 700-token output limit, sent twice (cold, then warm), decode tok/s.
2. **Hard-5** — five adversarial reasoning/coding questions, 32K thinking budget. Scored pass/fail per question.
3. **Agentic coding** — nine small real tasks: three code tasks (a warehouse-billing bug, a partial-refund feature, removing a legacy pager channel), three parametric CAD tasks (a ribbed wall bracket, a box with a screw joint, a card tray for an eGPU stand), two electronics tasks (repairing a four-connector control board, a USB-C 3.3 V clock generator) and one algorithm task (instant reservations along a corridor). Driven by a CLI agent harness with a 1800 s cap each, scored 0–1.0 by an automated checker plus a reviewing model.
4. **A real research task** — find the correct speaker-adapter dimensions for a 1999 Ford Escort front door, with live web access, through a Claude Code → local-gateway path with a critique hook that can reject the answer.

**Limits, stated plainly:**
- n=1 per cell. No repeats, no confidence intervals, no significance testing.
- The large Signal-2's Hard-5 and agentic results were collected on **Dec 2**, the small one's on **Dec 4** — same exam, same 1800 s cap, different night. The speed numbers were re-measured on the same script the same night.
- Scores are not pure pass/fail: some runs hit the time cap but still produced complete artifacts and were scored 1.0; one 0.91 is a missing sub-detail, not a wrong answer.
- The 0–1 scoring, the task set and the harness are ours, not MMLU or SWE-bench. Someone else's harness will produce different numbers.

---

## Results

### Speed (warm, tok/s)

| Model | Cold | Warm |
|---|---:|---:|
| Signal-2 large | 57.4 | 64.9 |
| Signal-2 small | 70.6 | 93.9 |
| Gyro-S v3 | 81.6 | 109.1 |
| Qwen4-35B-A3B | — | 110–136 (from logs) |

### Hard-5 (32K thinking budget)

| Model | Score | Time | Failure pattern |
|---|---:|---:|---|
| Signal-2 large | 3/5 | 31 min | mixed |
| Signal-2 small | 2/5 | 22 min | code answer crashed with IndexError (S1) |
| Gyro-S v3 | 1/5 | 19 min | missed the Turkish question (S5) |
| Qwen4-35B-A3B | 1/5 | 17 min | burned the whole 32K budget on S1–S3, empty answer; weak Turkish |

### Agentic coding, 7 common tasks (score · wall clock · tool steps)

| Task | Signal-2 large | Signal-2 small | Gyro-S v3 | Qwen4-35B-A3B |
|---|---|---|---|---|
| p2_devre | 1.0 · 288 s · 17 | 1.0 · 67 s · 4 | 1.0 · 216 s · 12 | 1.0 · 58 s · 3 |
| d3_egpu | 1.0 · 1292 s · 37 | 1.0 · 287 s · 13 | 1.0 · 1800 s timeout · 56 | 1.0 · 1161 s · 69 |
| k2_ozellik | 1.0 · 748 s · 40 | 0.91 · 251 s · 12 | 0.91 · 268 s · 19 | 1.0 · 225 s · 19 |
| p1_pcb | 1.0 · 1344 s · 28 | 1.0 · 213 s · 10 | 1.0 · 253 s · 18 | 1.0 · 181 s · 9 |
| d2_duzelt | 1.0 · 1800 s timeout · 66 | 1.0 · 144 s · 6 | — | 1.0 · 369 s · 22 |
| d1_parca | 1.0 · 1800 s timeout · 73 | 1.0 · 1729 s · 83 | — | — (night ran out) |
| k4_algo | 1.0 · 1426 s · 48 | 1.0 · 1010 s · 53 | — | **0.0** · 1212 s · 6 |
| **Total** | **7.00 · 145 min · 2 timeouts** | **6.91 · 62 min · 0 timeouts** | (4 tasks) 3.91 · 42 min | (6 tasks) 5.00 · 53 min |

On k4_algo Qwen4 stopped after 6 steps without starting the work (0.0); it did not get to d1_parca before the night ran out.

### The real research task

| Model | Time | Tool calls | Critique gate |
|---|---:|---:|---|
| Signal-2 small | 10.2 min | 82 | passed first pass |
| Signal-2 large | ~60 min | 121 | stopped twice, had to redo a wrong part match |
| Qwen4 | 13 min | — | 2 objections; missed the key measurements, misspelled Turkish |

Both Signal-2 variants found the same core numbers (hole 113 mm, outer ring 204.5 mm, height 40 mm); the small one was ~6× faster on a genuinely real task.

---

## Failure ledger — what broke, where

If you are the one maintaining one of these models or engines, this is the short version. Everything below is in the logs.

| Model | Test | What failed | Evidence |
|---|---|---|---|
| Signal-2 large | Agentic: d1_parca, d2_duzelt | hit the 1800 s cap twice; artifacts were complete enough to score 1.0, but it took 145 min where the small one took 62 | `results/agentic-run.log`, `results/run-notes-tr.md` |
| Signal-2 large | Research task | 121 tool calls, critic stopped it twice; one wrong part match had to be redone | `results/research-escort-large.md` |
| Signal-2 small | Hard-5, S1 | its code answer crashed with IndexError | same log |
| Signal-2 small | Agentic: k2_ozellik | 0.91 — v2 missed a required sub-detail (returned None) | `results/run-notes-tr.md` |
| Gyro-S v3 | Hard-5, S5 | missed a plain Turkish accounting question | same log |
| Gyro-S v3 | Agentic: d3_egpu | 1800 s timeout after 56 tool steps | `results/agentic-run.log` |
| Qwen4-35B-A3B | Hard-5, S1–S3 | burned the full 32K thinking budget and returned empty content | `results/research-escort-qwen4.md`, `results/run-notes-tr.md` |
| Qwen4-35B-A3B | Agentic: k4_algo | 0.0 — gave up on the task | `results/run-notes-tr.md` |
| Qwen4-35B-A3B | Research task | missed all four key measurements; Turkish output misspelled ("zigre", "yanıcı") | `results/research-escort-qwen4.md` |

The four things we would fix first are in [Notes for the people building these models](#notes-for-the-people-building-these-models).

## What was actually asked, and what came back

Scores are not enough to improve a model, so the raw material is in the repo:

- [samples/hard5/](samples/hard5/) — the five hard questions, every model's full answer, the expected answer, and the per-answer verdict with the reason (wrong number, empty answer, IndexError).
- [tasks/](tasks/) — the nine agentic prompts, verbatim.
- [samples/agentic-failures.md](samples/agentic-failures.md) — every non-perfect agentic cell, with the checker's reason and what the model said it had done.

## Six things we did not expect

1. **The fastest Strata build was not the strongest.** Gyro-S v3 had the best warm tok/s of the three Strata builds (109) and, with Qwen4, the lowest Hard-5 (1/5). It ran only 4 of the 7 agentic tasks and hit the 1800 s cap on one of them. Picking by tok/s alone would have picked it.
2. **The gap between the big and small variant is mostly tool steps, not quality.** Same 7 tasks: 7.00 vs 6.91 points, but 145 vs 62 minutes. On p2_devre the large model took 17 steps where the small one took 4. The small one is not smarter; it wanders less.
3. **A thinking budget can eat the answer.** Qwen4 at "high" effort spent all 32K tokens thinking on three of five questions and returned nothing. Same model, lower effort, might have scored better. Budget defaults deserve to be task-aware.
4. **Turkish is a separate skill, and it is not measured by the usual benchmarks.** Two of four models failed a plain Turkish accounting question or produced misspelled Turkish. If you serve Turkish users, test Turkish.
5. **A timed-out run is not a failed run.** The large model hit the 1800 s cap twice but had already written complete artifacts; both scored 1.0. Throughput, timeouts and quality are three different columns and all three matter.
6. **Small variants are the right daily driver here.** We moved our default to the small one and kept the big one for the hardest one-shot problems. On these seven tasks it scored 6.91 against 7.00 in 62 minutes against 145.

---

## Notes for the people building these models

Four notes — two for model builders, two for engine builders — that came out of this run. Take the ones that are yours and ignore the rest:

1. **Small-sibling quality.** The small build kept ~99% of the large build's agentic score (6.91/7.00) in 2.3× less wall-clock time. If your roadmap has a "small variant" line, this is evidence it is not a toy — it is the model most people will actually run.
2. **Thinking-budget defaults.** A high-effort default that returns an empty answer after 32K tokens is a bad default. A per-task or per-prompt budget heuristic would have changed Qwen4's score here.
3. **Turkish.** Two models lost points on Turkish output that no English benchmark would catch. A small Turkish eval set (accounting, office text, everyday Q&A) would make this visible earlier.
4. **MTP draft vocabulary on Windows.** The configured `mtp/rt/draft_vocab.bin` is the general vocabulary (SHA256 B1E1D3…, 425 KB); the Latin draft file (`data/draft_vocab_latin.bin`, 248 KB) is not wired in by the setup step we followed. The engine has a `--mtp-draft-vocab FILE` override, which this run did not use — we have not measured the delta. Expected ceiling: a few percent on mixed agent work — small, but free if you are going to test it. Reported upstream: [Strata #8169](https://github.com/Niko1221/Strata/issues/8169).

---

## What we did NOT test

- Repeated runs, multiple seeds, or any statistical treatment.
- 262K / 128K context effects on answer quality (we ran 131K, we did not stress it).
- The refusal test on the small model at the time of writing. It ran the next morning: 5/5 with and without the refusal-removal vector, on a soft five-prompt set ([run notes](results/run-notes-tr.md)).
- Two tasks (the pager-removal task and the warehouse-billing debug task) because the night ran out.
- Power draw, thermals, or long-run stability.
- Any model that is not in the table above.

---

## Support the people in this report

Everything above ran on work that other people gave away. If this report saved you a weekend, send some of that value back to them, not to us.

| Who | What we used | How to support them |
|---|---|---|
| **AgentionAI** | The Signal-2 tune and the Gyro quants of Qwen3.8-Flash-Next: three of the four builds here | [GitHub Sponsors](https://github.com/sponsors/agentionai) · paid custom tunes and quants ([Work with AgentionAI](https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF#work-with-agentionai)) · [Marshall](https://marshall.agention.ai), their open coding agent |
| **Strata** (Niko1221) | The engine that runs a 35 GiB MoE on a 24 GB card by keeping experts in RAM | [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy Me a Coffee](https://buymeacoffee.com/strataengine) · [issues](https://github.com/Niko1221/Strata/issues) with logs |
| **llama.cpp** (ggml-org) | The engine for the Qwen4 run, and the GGUF format every build here ships in | [GitHub Sponsors](https://github.com/sponsors/ggml-org) |
| **Unsloth** | The Qwen4-35B-A3B UD-IQ4_XS quant | Use their quants and credit them: [unsloth on Hugging Face](https://huggingface.co/unsloth) |
| **Qwen team** | The base models under all four builds | Cite them when you publish results |

**If you publish open weights and need evidence for a sponsor or a grant:** every number here is CC BY 4.0. Quote it, link it, keep the n=1 caveat. The small-variant result (6.91 of 7.00 in 2.3× less wall-clock time) is yours to use.

**If you want your build run through the same tasks:** open an issue. We run what fits on one 24 GB card plus 64 GB of RAM, when the machine is free, and publish the result whether it is good or bad.

**If you are a company running these models in production:** a monthly sponsorship to the engine and the quantizer at the bottom of your stack costs less than one hour of the GPU time they save you.

---

## Reproduce / reuse

This repository ships what we actually ran: `scripts/speed.py`, `scripts/PROTOCOL.md` (the harness loop and scoring rules), `results/` (raw logs, the detailed run note, the three research reports), `tasks/` (the nine prompts verbatim) and `samples/` (every hard-5 answer, the expected answers, and the rejection reasons). The checker code is the one thing not included.

Suggested reuse: take the *method* (tasks/hour + tool steps + a real research task), not our numbers.

**License:** text CC BY 4.0; scripts MIT. **Corrections welcome** — especially if you can rerun any cell with more samples.

**Mirror:** the same package (logs + card) is on Hugging Face: [bottleneckmaxxer/local-moe-bench-logs](https://huggingface.co/datasets/bottleneckmaxxer/local-moe-bench-logs).

---

*If you want to cite this: “Tasks per hour, not tokens per second — a single-GPU MoE field report, Dec 2026.”*
