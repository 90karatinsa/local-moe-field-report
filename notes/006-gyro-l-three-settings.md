<p align="center"><img src="../assets/note-006-gyro-l.png" alt="Gyro-L on one RTX 3090: 65 to 81 tok/s from three settings. Same unpatched Xolotl build, 48K-token coding conversation. 24 GB Field Notes 006" width="100%"></p>

# Gyro-L on one RTX 3090: 65 → 81 tok/s from three settings
### Same unpatched Xolotl build · 48K-token coding conversation · Windows

*14 December 2026 · one machine · raw logs in [results/006](../results/006/)*

**In short.** We had capped Xolotl's CPU expert pool at nine workers (`--pool-workers 9`). We replaced that cap with three settings and changed no code. On warm follow-ups, Gyro-L's decode went from 65 to 81 tok/s (median of two runs per setting, run alternately). In wall time, the median follow-up answer (up to 400 tokens) went from 7.3–7.8 s to 6.0–6.5 s per run. We did not test answer quality.

## Try it

Remove `--pool-workers` if you set it, and add:

```
--pool-tasks 90 --kv-resident 65536 --pool-cores 2,4,6,8,10,12,13,14,15,16,17,18,19
```

- **Check your worker list before you copy the last flag.** At start Xolotl prints `pool workers on logical processors …`. Its help says the default is one worker per physical core, except the core the host thread uses. On our i5-14500HX that should be the same 13 workers as the list above. If you never capped the pool and the startup line already shows one worker per physical core, try only `--pool-tasks 90 --kv-resident 65536`. The CPU numbers are ours: the engine's log labels 2, 4, 6, 8 and 10 as P-cores and 12–19 as E-cores, and the host thread runs on 0.
- **`--kv-resident` can make long prompts slower.** It keeps the whole KV cache in pinned system RAM and 65,536 cells of each attention (QSA) layer in VRAM, and the freed VRAM goes to expert slots. The engine logs how many KV block reads hit VRAM: by the end of both 48K runs with the flag, 99.5 % had. With a 255K prompt the first read took longer, and in our test that cost more time than faster decode saved (see [Long prompts](#long-prompts-when---kv-resident-costs-time)).
- **Leave VRAM headroom.** With `--vram-reserve-mib 100`, the engine warned that 0 MiB of VRAM was free after loading, in all four runs, with and without the flags. Decode did not stall in these runs, but that is a narrow margin.

## What each setting does

The numbers in this section come from separate pairs on other builds and days, so they do not add up to the 25 %.

- **`--pool-tasks 90`** splits each phase of CPU expert work into 90 tasks instead of the 30 the engine chose here by default. With 30, an E-core finished the last gate/up task in about 99 % of phases while the P-cores waited. With 90, that fell to 54–65 %, and CPU pool time per expert fell from 123 to 102 µs. That pair used nine workers and our patched build. Its decode rates fell inside the spread of repeated control runs, so we have no clean tok/s number for this flag alone.
- **`--kv-resident 65536`**: with a 229,376-token limit, the KV in pinned RAM was 2.71 GiB. On our patched build, adding only this flag grew the expert cache from 7,011 to 8,192 slots, so fewer experts ran on the CPU, and decode went from 81.3 to 92.6 and 87.2 tok/s (one run without it, two with it; 13 December).
- **13 workers instead of 9** (five P-cores plus all eight E-cores, instead of four E-cores). We did not isolate the worker count.

Together, in the four runs below: CPU pool time per expert went from 162–163 to 123–129 µs. Experts computed on the CPU per layer per step went from 1.29–1.48 to 0.95–1.02. Time per generated token went from 15.3 to 11.8–12.8 ms. One step is one verification window: the engine checks several drafted tokens at once (from the MTP head or from earlier text), and a step emitted 1.7–1.9 tokens on average.

## Setup and method

- One RTX 3090 24 GB over OCuLink (PCIe 4.0 x4), Windows, i5-14500HX, 64 GB DDR5-5600. The laptop's RTX 4060 was not used.
- Model: plain Gyro-L, `Qwen3.8-Flash-Next-Gyro-L-TQ3_0-noPLE.gguf`, with its separate PLE file (AgentionAI). [Note 002](002-gyro-l-3090-windows.md) used the abliterated variant.
- Engine: unpatched Xolotl, the executable we built on 7 December. All four runs used the same executable path and reported engine 0.1.54.
- Settings shared by both arms: MTP draft with `--spec 3` and our extended Latin/Turkish draft vocabulary, KV int8, `--adapt-async 1`, a 229,376-token limit, a 4 GiB budget for parked conversations and tail skip 7. Tail skip is lossy. On a cache miss the engine can skip some low-ranked experts, so output is not repeatable ([Note 002](002-gyro-l-3090-windows.md)). The first line of each engine log in [results/006](../results/006/) is the full command line.
- The test is one conversation per run. The first measured request was 48,885–48,886 tokens in total: the source of a game project (private), followed by a code question in Turkish. Eight follow-up questions came next in the same conversation, each with up to 400 generated tokens. Each follow-up carried the model's previous reply, cut to 1,500 characters, so the conversations differ a little between runs. 31 of the 32 follow-ups reached 400 tokens; one, in run 4, stopped at 137. We report the median decode rate of the eight follow-ups. It counts generation only, not prompt reading.
- The server was restarted for every run, and the two settings ran A B A B on one evening. Repeats of one setting differ: 78.0 and 84.6 for the three settings. One run per setting would not be enough.

| Run, in order | Setting | Decode tok/s | Follow-up, median wall time | Expert slots in VRAM |
|---|---|---:|---:|---:|
| 1 | `--pool-workers 9` | 65.9 | 7.3 s | 7,011 |
| 2 | three settings | 78.0 | 6.5 s | 8,193 |
| 3 | `--pool-workers 9` | 64.3 | 7.75 s | 7,011 |
| 4 | three settings | 84.6 | 5.95 s | 8,193 |

*Wall times include reading the new text of each turn. Reading the 48K first prompt took 37–38 s in all four runs. Medians per setting: 65.1 and 81.3 tok/s, +24.9 %. Run by run: +18 % and +32 %.*

Note 002's 82.9 tok/s is a different test (abliterated weights, a 160K limit, 2,500-token outputs). Do not compare it with these numbers.

## Long prompts: when `--kv-resident` costs time

The test used one 255,374-token prompt with the limit set to 262,144, then two follow-ups. The prompt is the 48K source repeated about five times, which may be easier to process than a real 255K codebase. Each turn had up to 400 generated tokens, and each setting ran once. These two runs used our patched build (next section), with the same pool settings as above. The only setting we changed was KV residency; follow-up lengths varied with the replies.

| KV | Expert slots in VRAM | Reading the prompt | Decode, turn 1 / 2 / 3 | All three requests |
|---|---:|---:|---|---:|
| all in VRAM | 6,751 | 194.9 s | 72.7 / 78.2 / 83.1 tok/s | 213.0 s |
| `--kv-resident 65536` (3.09 GiB in RAM) | 8,161 | 209.6 s | 81.8 / 88.5 / 93.4 tok/s | 226.3 s |

Decode was faster with the flag on every turn, but the first answer arrived 14.0 s later, because reading the prompt took 14.6 s longer. The two follow-ups were then 0.6 s and 0.1 s faster. For a few questions on one long document, keeping all KV in VRAM was 13.3 s faster in total. Follow-ups reused the cached conversation and read 395–447 tokens each, in 0.95–1.38 s.

We did not run a recall test at this depth. Note 002 found a needle in a 204,556-token prompt.

## Our kernel patches

We wrote three patches, on local branches and not upstream:
- an AVX2 gather for the CPU expert rows;
- 8-lane CUDA rows for experts in VRAM;
- a narrower AVX2 CPU decode that uses AVX-VNNI.

Our parity tests found no differences from the old code. For the last patch, we compared one expert in each of the 48 layers at four token counts, and all 192 comparisons matched bit for bit.

The last patch cut CPU pool time per expert from 92–95 to 75 µs. Decode was 89.4 tok/s, and a step took 20.14 ms; the two runs without it gave 92.6 and 87.2 tok/s, and 20.92 and 20.02 ms. So the faster CPU code did not show up in tok/s. For the first patch, two pairs disagreed: 69.3 → 79.0 and 72.7 → 72.7 tok/s. We have no clean measurement of the three patches together. Our next step is to profile the GPU's serial work in each layer (attention, dense projections, routing).

## What was slower

- **The RTX 4060 8 GB as a second expert tier** (our patch, with asynchronous peer dispatch): 55.0 tok/s, against 87.2 and 92.6 on the 3090 alone, although the 4060 held 2,671 experts. The engine's `GPU-reach wait` averaged 23.75 ms per step, against 12.71 ms in the 92.6 run. That run also used a different build and a different pinned-memory limit, so we cannot say which part cost the time. Note 002's earlier two-card test reached 63.6.

## Limits

- One machine, Windows, one Gyro-L variant (with its separate PLE file), two runs per setting in the main table.
- We did not test answer quality, or whether the answers change between the two settings. The engine's help says worker placement never changes a result; we did not check the task split or KV residency ourselves. Tail skip 7, used in every run, already makes output non-repeatable.
- Follow-ups were up to 400 tokens. We did not repeat Note 002's 2,500-token runs with these settings.
- The test prompt is a private codebase, so the exact conversation cannot be replayed. The questions and settings are in [results/006](../results/006/).

## Support the people in this report

- **AgentionAI** (Gyro format and the Gyro-L files): [GitHub Sponsors](https://github.com/sponsors/agentionai) · [Buy me a coffee](https://buymeacoffee.com/agentionai)
- **Indras-Mirror** (Xolotl engine): [GitHub Sponsors](https://github.com/sponsors/Indras-Mirror)
- **Niko1221** (Strata): [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy me a coffee](https://buymeacoffee.com/strataengine)
