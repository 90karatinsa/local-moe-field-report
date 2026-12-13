<p align="center"><img src="../assets/note-005-field-notes.png" alt="Tinfield can see the bug when shown the code; unprompted, three artifacts scored 11, 12 and 16 of 16 follow-on checks. Task 03 totals out of 42 for six local coding setups. 24 GB Field Notes 005" width="100%"></p>

# Six local coding setups, and the bug Tinfield could see when asked
### 24 GB Field Notes 005 · Coding checks, 48K decode, and the difference between spotting a bug and preventing it

*12 December 2026 · Measurements and experiments from 10–12 December · Small n, one codebase*

*Correction, 13 December 2026: Tinfield's 23/25 on Task 10 came from a run with a stop hook that sends the agent back to work when its report or checklist is incomplete. Its run without the hook scored 20/25 (follow-on 7/10). The table and the first result line now show both. No other number changed.*

**Result**

- Three challengers completed both coding tasks. None scored above Tinfield Compact on both: Qwen4 matched its best Task 03 artifact at 39/42 and scored 19/25 on Task 10 against Tinfield's 20/25 without a stop hook (23/25 with one). The Sonnet reference scored 42/42 and 25/25.
- Several smaller models cleared the speed gate. In the fixed 48K completion test, GigaChat4's median was 160.35 tok/s on one RTX 3090. Its Task 03 failed to start cleanly, and the interrupted Task 10 artifact scored 12/25 against a starting score of 17/25.
- Three archived Tinfield artifacts scored 33, 36 and 39 on Task 03. A fresh review improved one artifact's follow-on score from 8/16 to 9/16. Given the relevant code and a focused question, Tinfield identified the persistence bug in all 16 attempts under each of two inference profiles.

[Note 004](004-tinfield-compact-3090.md) followed Tinfield through blind reviews and runs that stopped early. Here we score the code left behind, measure decode separately, and ask where a working first step fails on the next state transition.

## Two coding tasks

The Windows machine has an RTX 3090 24 GB over OCuLink, an RTX 4060 Laptop GPU and 64 GB DDR5. Agent runs went through Claude Code and claude-code-router with tools available. The tasks came from the same unreleased JavaScript game as the previous notes. Task 03 adds a scheduled event and Task 10 fixes units getting stuck. A seeded Node battery scores direct requirements and follow-on behavior such as save–reload–resume, retries after a blocked trigger, and regressions in shared code.

| Setup | Task 03 /42 | Follow-on /16 | Task 10 /25 | Follow-on /10 |
|---|---:|---:|---:|---:|
| Starting code | 6 | 1 | 17 | 7 |
| Sonnet (cloud reference) | 42 | 16 | 25 | 10 |
| Tinfield-1 Compact, selected artifacts | 33 / 36 / 39 | 11 / 12 / 16 | 20 (no hook) / 23 (stop hook) | 7 / 9 |
| Qwen4-35B-A3B, UD-Q4_K_XL | 39 | 14 | 19 | 7 |
| ProgramGen-27B, Q4_K_M | 35 | 13 | 18 | 7 |
| Qwen4 OMP v3, Q4_K_M + LoRA + MTP | 32 | 10 | 21 | 7 |
| GigaChat4-37B-A4B | — | — | 12 (interrupted) | 4 |
| Sage-Evolve-35B | 6 (wrong task) | 1 | — | — |

Task 03 has 26 direct checks and 16 follow-on checks. Task 10 has 15 and 10. Task 10's starting code already passes seven follow-on checks, so the completed challengers' gains there came from the direct checks. On Task 03, Qwen4's report said it excluded indoor spawn points. Forcing an entry next to a building put 18 of 56 units inside. ProgramGen put 25 of 56 inside. On Task 10, OMP got all ten units through the main scenario, then five of ten through an alternate seed.

GigaChat4's first Task 03 request exceeded 64K. The 128K retry missed the gateway's startup window, and the 6/42 in the log came from scoring unchanged code. Sage passed a short tool smoke test, then reported work on a different task. Its game source matched the starting hash. Sage's Task 10 was deferred.

In a side run, ERNIE Maya-S reached 35/42 in an interrupted Task 03 snapshot. Maya-XS was stopped before editing source.

## Decode in agent logs and in a fixed prompt

| Agent requests | Context | Decode median |
|---|---|---:|
| Tinfield Compact, MTP | 40–52K, 18 requests | 114.25 tok/s (99.7–152.6) |
| Qwen4 Q4, initial single-GPU/CPU placement | 40–52K, 6 requests | 44.20 tok/s |
| Qwen4 Q4, split across both GPUs | 40–52K, 34 requests | 108.17 tok/s |
| Qwen4 Q4, split across both GPUs | 47–49K, 6 requests | 98.78 tok/s |

Qwen4 initially filled the 3090, left six layers' experts on the CPU and used 2.2–2.5 GiB of shared GPU memory. The new profile split layers across both GPUs, removed CPU experts and reduced the microbatch from 2,048 to 512. It kept MTP, Q8 KV and 128K capacity. Several settings moved together, and the agent requests varied. The run also survived a power interruption and resumed in the same session.

For the fixed-prompt tests, we used 49,152 input tokens and 512 output tokens from a code-derived workload, with an empty prompt cache. Each median below represents three completed repeats per arm, except where noted. MTP is multi-token prediction used for speculative decoding.

| Setup | GPU placement | Decode with MTP | Decode without MTP |
|---|---|---:|---:|
| GigaChat4 IQ4_XS | 3090 | 160.35 | 100.17 |
| Sage-Evolve Q4_K_M | 3090 | 120.00 | 105.97 |
| ProgramGen Q4_K_M | 3090 | 75.50 | 36.76 / 36.74 (two repeats) |
| ProgramGen Q4_K_M | Both GPUs | — | 24.99 |
| Qwen4 OMP v3 | Both GPUs | 108.40 (LoRA + MTP) | 61.79 (LoRA), 70.90 (base) |

All values are tok/s. GigaChat4 used a dedicated CUDA build for Ampere. Draft acceptance was 85.2% for GigaChat4 and 42.7% for Sage on this prompt. ProgramGen fit on the 3090 with MTP, peaking at 19,432 MiB of physical VRAM. Two attempts at the third single-GPU repeat with MTP off stalled during prefill. A later check under the actual 128K agent profile produced no usable result.

OMP's three-arm test used the same base. With CUDA graphs enabled, its LoRA reduced decode from 70.90 to 61.79, and adding the dedicated draft head raised it to 108.40. The graphs-off LoRA + MTP series returned 56.27 tok/s. The separate Qwen4 agent run used a different checkpoint and quantization, so 39/19 versus 32/21 cannot isolate the LoRA's effect on coding.

On 12 December, the reboot left the machine without its usual GPU overclock and fan profile from about 02:50 to 08:20 local time. This covered the GigaChat4 and Sage fixed-prompt runs and part of the Qwen4 agent sample. Later ProgramGen and OMP logs recorded the 3090 memory clock at 10,801 MHz under load. We have no matched stock-versus-overclock test for these rows.

Two ERNIE tuning passes illustrate the gap between speeding up one stage and speeding up decode. With Maya-S, frequency-based expert promotion moved the 48K agent-prompt median from 15.7 to 14.7 tok/s across three repeats per arm. With Maya-XS, a revised CPU expert kernel dropped median pool time from 22.07 to 17.32 ms per token, while total decode went from 19.34 to 19.44 tok/s across two repeats per arm. Expert cache hits and continuations varied between runs.

## What the three model searches found

We screened for usable weights and an inference path on this machine, at least 60 tok/s around 48K, and evidence of better repository work. The first pass led to GigaChat4 and Sage. The second added the dense ProgramGen-27B and shortlisted Swift Qwen4, Nemotron Bolt and Groot. The third looked specifically for a Flash-Next coding derivative and brought Qwen4 OMP v3 into the tests. Swift variants, KAT-Coder and Logics-SWE stayed on the shortlist without local task scores.

The ProgramGen paper reports DeepSWE v1.1 moving from 41.6 to 60.2 for its released supervised checkpoint in its own setup. The 63.7 we initially attributed to a ProgramGen RL run belongs to a separate ISTA Qwen4 quantization result. OMP's published results used oh-my-pi, while our coding tasks used Claude Code. [ProgramGen paper](https://arxiv.org/html/2612.03336v1) · [ISTA results](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#results) · [OMP report](https://github.com/wolfiesch/omp-lora)

Orenda SWE-Gen AgentRL V6 is a Flash-Next RL derivative. The BF16 checkpoint spans about 360 GB, and its card describes six updates and 192 trajectories. The recorded weight spot check covered layers 0, 20 and 40. About 95% of sampled BF16 values were bit-identical to the base, with relative differences of roughly 4–7 × 10⁻⁵ and 0.04–0.07% of sampled Q8 codes changing on requantization. In the Tinfield sample, experts and routers matched the base while the attention weights differed. This is a tensor spot check. We did not run a quantized Orenda or measure its coding behavior. [Orenda model card](https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V6-BF16)

## Giving Tinfield one more chance to catch its own mistake

In the earlier blind reviews, Sonnet ranked first in 16 of 18 comparisons that included it. Five of six reviewed Tinfield Task 03 artifacts had a save/load defect. Some reviews reused code. The concrete failure was an event that could trigger again after loading because the state marking it as already run was missing from the save. Seeds that schedule the event late can hide that bug.

| Task 03 intervention | Total /42 | Follow-on /16 |
|---|---:|---:|
| Plain system prompt, A1 | 30 | 6 |
| Ten lifecycle and verification rules, B1 | 32 | 11 |
| Same rules, B2 | 31 | 7 |
| Separate Tinfield review, before → after feedback | — | 8 → 9 |
| Stop hook with a Sonnet review turn, before → after | 33 → 34 | 11 → 11 |

The rules trial stopped after three of ten planned runs, all on Task 03. The fresh Tinfield review caught a duplicate-ID bug. Its scenario jumped ahead after reloading and skipped the window in which the event could fire twice. A separate end-of-task follow-on hook run was interrupted during verification. The comparison hook can flag a missing report or a test that still passes with a change reverted. The independent battery is what checks the patch's behavior.

**The probe.** We handed the model the relevant code from one patch. Each profile got eight guided prompts and eight open prompts. The daily Tinfield profile, a profile with tail skip disabled, FP16 KV and steering disabled, and Sonnet each identified the same bug 16/16 times. The Tinfield profiles still used Compact weights. The probe measures diagnosis after the relevant code has been selected. It leaves open which changes would help the model select that scenario during a full task.

A separate five-question tool-using exercise was our check on a shorter-thinking control vector. The vector scored 4/5 and 5/5. The original unsteered run used 67,268 tokens, but an unsteered rerun also scored 5/5 using 48,747, between the two vector runs at 42,185 and 49,001. The two soft-budget prompts scored 2/5 each. The vector stayed in the optional fast profile. These runs did not establish a repeatable speed gain.

## Keeping the general tests blind

We wrote small tasks around a job queue, shop coupons and seat reservations, then prepared a render-farm task. The first queue run scored 16/16 while its checker and answer materials were visible from the agent's workspace. We discarded the score. Candidate workspaces should contain the prompt and clean starter code. The operator can score the returned artifact after the run, with the checker, references and any conversation that exposes them kept outside the agent's reach.

## Caveats

- One codebase, two full coding tasks and mostly one completed artifact per setup. The 33–39 range comes from three selected Tinfield artifacts under historical setups. It is neither a confidence interval nor a controlled repeat of identical settings.
- The Task 03 battery was revised to capture three findings from the blind reviews. For Task 10 it agreed with the reviewers on 206 of 214 recorded comparisons, which include repeated artifacts and exclude points the reviewers did not address.
- Decode excludes prefill and tool time. A fixed completion and a slice of live agent requests answer different questions. Context size, engine, quantization, inference settings and GPU placement varied.
- The system-prompt experiment is incomplete. The probe examines one bug on one fixed artifact. The sampled weight distances and publisher benchmarks cannot establish how a derivative will behave here.
