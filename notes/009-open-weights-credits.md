<p align="center"><img src="../assets/note-009-credits.png" alt="Selected local builds, and whose work they stand on: Qwen, Mistral with NVIDIA, DeepSeek, Meta. Ten builds from the first report and Notes 002–008, with builder, engine, one result and one failure each. 24 GB Field Notes 009" width="100%"></p>

# Selected local builds, and whose work they stand on: Qwen, Mistral with NVIDIA, DeepSeek, Meta
### 24 GB Field Notes 009 · One lookup table for the first report and Notes 002–008: base model, builder, engine, a result for it and a result against it, then the people to credit

*21 December 2026 · no new measurements · each row links to the note that measured it*

**In short.** This index groups selected results from the first report and Notes 002–008, measured mostly on one RTX 3090 with 64 GB of RAM, into ten rows. Eight rows stand on Qwen bases (Qwen3.8-Flash-Next and Qwen4-35B-A3B), one on Mistral 5 Nano Preview, which Mistral pretrained jointly with NVIDIA, and one on DeepSeek-V4.1-Flash. Each row gives the builder, the engine, one observed result and one limitation or failure, and the note to read before quoting either. Other builds we measured, such as the six setups of [Note 005](005-six-coding-setups-one-battery.md) and Nanbeige in [Note 004](004-tinfield-compact-3090.md), are not repeated here. After it: what each lab released that these results depend on, and the people between the lab and our machine. All text is CC BY 4.0 and the scripts are MIT. Run counts and the published evidence differ by row; see each source.

## The builds

| Build | Base (lab) | Built by | Engine | Source | Observed result | Result against it |
|---|---|---|---|---|---|---|
| Signal-2 large / small | Qwen3.8-Flash-Next (Qwen) | AgentionAI tune and Gyro-M / Gyro-S quants | Strata | [first report](../README.md) | 7.00 points in 145 min (large) and 6.91 in 62 min (small) on seven agentic tasks | Large hit the 1800 s cap twice; small's Hard-5 code answer crashed with an IndexError |
| Gyro-S v3 | Qwen3.8-Flash-Next (Qwen) | AgentionAI | Strata | [first report](../README.md) | Fastest warm decode of the three Strata builds, 109 tok/s | Hard-5 1 of 5; ran four of the seven agentic tasks, one of them timed out |
| Qwen4-35B-A3B UD-IQ4_XS | Qwen4-35B-A3B (Qwen) | Unsloth | llama.cpp | [first report](../README.md) | 5.00 points on six agentic tasks | Hard-5 1 of 5; 0.0 on k4_algo |
| DeepSeek, full local build | DeepSeek-V4.1-Flash-1017 (DeepSeek, MIT) | community quant | Project Maya | [run log](../results/agentic-run.log) | Ran all five Hard-5 questions locally, in 39 min | 0 of 5 passed |
| Flash-Next Gyro-L, abliterated (002, 003) and plain (006, 007) | Qwen3.8-Flash-Next (Qwen) | AgentionAI; abliteration by huihui-ai | Strata, then Xolotl | [002](002-gyro-l-3090-windows.md), [003](003-gyro-l-agent-log.md), [006](006-gyro-l-three-settings.md), [007](007-qwen4-gyro-l-3090.md) | 15 → 83 tok/s with lossy tail skipping (002); 65 → 81 tok/s on warm 48K follow-ups (006); 41 of 42 on Task 03 (007) | 8 of 16 agent tasks accepted at first review, an upper bound (003, abliterated weights) |
| Tinfield-1 Compact | Qwen3.8-Flash-Next (Qwen) | badtheorylabs | Xolotl build of Strata | [004](004-tinfield-compact-3090.md) | Median 107.3 tok/s over 957 requests with at least 100 generated tokens | Runs stopped halfway; the note lists five reasons |
| Qwen4 Gyro-L | Qwen4-35B-A3B (Qwen) | AgentionAI | Xolotl | [007](007-qwen4-gyro-l-3090.md) | Read a 53.6K-token agent prompt in 9.6–11.0 s, answered at 211–213 tok/s with our Latin and Turkish draft vocabulary (193.0 with the default one) | 34 and 8 of 42 on Task 03 |
| Qwen4-35B-A3B UD-Q4_K_XL, abliterated | Qwen4-35B-A3B (Qwen) | community | llama.cpp | [007](007-qwen4-gyro-l-3090.md) | 39 of 42 on Task 03, 19 of 25 on Task 10 | 166 min on Task 03, including an engine restart onto two GPUs; that time is not comparable |
| GSQ-RCO, with and without a Turkish LoRA | Qwen4-35B-A3B (Qwen) | ISTA-DASLab quant, tech006 LoRA | llama.cpp | [007](007-qwen4-gyro-l-3090.md) | With the LoRA, one blind reviewer flagged 16 wording problems in ten Turkish answers, against 30 without | The planted line appeared in 2 of 2 base answers and 0 of 3 LoRA answers on the 20K needle test |
| Mistral 5 Nano Preview, MXFP4 | NemoChonk-Nano-95B-A7B-Preview (Mistral, with NVIDIA) | AtomicChat | llama.cpp PR #35028 | [008](008-mistral5-nano-3090.md) | 41 and 36 of 42 on Task 03, 21 and 18 of 25 on Task 10; 704 tok/s raw prefill without the MoE cache | Built-in template returned no tool calls in our test; run 2 repeated a save/load bug |

For scale: Sonnet, run as a cloud reference, scored 42 of 42 on Task 03 and 25 of 25 on Task 10 ([Note 007](007-qwen4-gyro-l-3090.md)). The highest local score on Task 03 is 41, shared by Flash-Next Gyro-L and Mistral 5 Nano's first run.

## Qwen

Eight of the ten builds stand on two Qwen releases: Qwen4-35B-A3B under Apache-2.0 and Qwen3.8-Flash-Next under Qwen's community licence. We never measured Qwen's own weights. Every row is a quant, a tune or an abliterated build made by someone else, so read each result as that build's result, not Qwen's.

What those bases made possible on a 24 GB card: an MoE that decodes at 83 tok/s with most of its experts in system RAM (Note 002), a 53.6K-token agent prompt read in about ten seconds (Note 007), and the highest local Task 03 score in the series (Note 007). Against them: the Qwen4 builds scored 34, 8 and 39 on Task 03 where Flash-Next Gyro-L scored 41, and two Hard-5 runs on Qwen bases scored 1 of 5.

## Mistral, and NVIDIA's part in it

Mistral 5 Nano Preview's model card says Mistral pretrained it jointly with NVIDIA. At 95.2B parameters, 6.7B active and 49.72 GiB on disk, it ran on one RTX 3090 with most of its expert weights in system RAM, using llama.cpp PR #35028 ([Note 008](008-mistral5-nano-3090.md)):

- At a configured context of 131,072 tokens, peak GPU memory was 23,645 of the card's 24,575 MiB.
- With `-ncmoe 28` and no MoE cache, a raw completion request read a 34,675-token prompt at 704 tok/s and answered at 38 tok/s.
- With the expert cache, an agent session on a 29-test Python task finished in 399 s with all 29 tests passing, 50 tool calls and no malformed tool-call response.
- Its first coding run tied the highest local Task 03 score in the series, 41 of 42.

Against it: the chat template inside the GGUF returned no structured tool calls until we passed the PR's own template, and run 2 repeated a save/load bug that Qwen4 Gyro-L made. Two runs are not enough to rank it against the Qwen builds. The test description and response excerpts for the template problem are in [results/008](../results/008/).

## NVIDIA

All of our local inference setups ran on NVIDIA CUDA, on an RTX 3090. Two other NVIDIA releases appear in our work:

- **Mistral 5 Nano Preview**, above, which NVIDIA co-pretrained.
- **OpenShell**, Apache-2.0, which NVIDIA donated to the CNCF Sandbox in November 2026. We used v0.1.12 on a Mac to sandbox an unattended coding agent. We publish no measurements of it here.

Against it: on 9 December the display driver reset nine times between 18:48 and 20:01 under load, and two runs were lost ([Note 004](004-tinfield-compact-3090.md)). We have no local measurements of Nemotron models, TensorRT-LLM, Dynamo or NeMo.

## DeepSeek

We used DeepSeek Harness, DeepSeek's open-source, MIT-licensed agent harness, to publish the first report to GitHub and Hugging Face; we did not benchmark the harness itself. A community quant of DeepSeek-V4.1-Flash, released under MIT, also ran our Hard-5 exam and scored 0 of 5 in 39 minutes ([run log](../results/agentic-run.log)). It was outside the four-model comparison of that report, and one run on one exam is not a measure of the model.

## Meta

llama.cpp, the engine under the first report and Notes 004, 007 and 008, takes its name from Meta's LLaMA, the open release it was first written to run. It is a ggml-org project, not Meta's. Outside this series we use Meta's SAM 3 and SAM 3.1 weights for text-prompted segmentation masks. No Llama model is measured here.

## The people between the lab and our machine

The labs released the bases; these people made the builds above run on one 24 GB card. Links checked on 21 December 2026.

| Who | Built on | What we used | How to support them |
|---|---|---|---|
| **AgentionAI** | Qwen | The Signal-2 tune, the Gyro quants of Qwen3.8-Flash-Next, Qwen4 Gyro-L | [GitHub Sponsors](https://github.com/sponsors/agentionai) |
| **Strata** (Niko1221) | Qwen | The engine that keeps MoE experts in RAM | [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy Me a Coffee](https://buymeacoffee.com/strataengine) |
| **Indras-Mirror** | Qwen | Xolotl, the engine from Note 002 on, and the Qwen4 MTP runtime files in Note 007 | [GitHub Sponsors](https://github.com/sponsors/Indras-Mirror) |
| **llama.cpp** (ggml-org) | Qwen, Mistral | The engine for the llama.cpp rows, and the GGUF format | [GitHub Sponsors](https://github.com/sponsors/ggml-org) |
| **ngxson** | Mistral | llama.cpp PR #35028, which added Mistral 5 Nano | [GitHub Sponsors](https://github.com/sponsors/ngxson) |
| **badtheorylabs** | Qwen | Tinfield-1 Compact | [badtheorylabs on Hugging Face](https://huggingface.co/badtheorylabs) |
| **huihui-ai** | Qwen | The abliterated Flash-Next build in Notes 002 and 003 | [GitHub Sponsors](https://github.com/sponsors/huihui-ai) |
| **Unsloth** | Qwen | The Qwen4-35B-A3B UD-IQ4_XS quant | Credit them: [unsloth on Hugging Face](https://huggingface.co/unsloth) |
| **ISTA-DASLab** | Qwen | The GSQ-RCO quant of Qwen4-35B-A3B and its n-gram table | [model page](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **tech006** | Qwen | The Turkish LoRA in Note 007 | [model page](https://huggingface.co/tech006/Qwen4-35B-A3B-Turkish-LoRA) |
| **jesdga95** | Qwen | Basalt, whose Qwen4 expert profile we used in Note 007 | [repository](https://github.com/jesdga95/basalt) |
| **AtomicChat** | Mistral | The MXFP4 GGUF of Mistral 5 Nano Preview | Credit them: [AtomicChat on Hugging Face](https://huggingface.co/AtomicChat) |

## If you work at one of these labs

- **Quoting.** Every number here is CC BY 4.0 and links to the note that measured it. Keep that note's caveats and run counts.
- **Tell us what to run.** Open an issue with a build that fits one 24 GB card and 64 GB of RAM. We publish the result whether it is good or bad.
- **Feedback channels.** Qwen: [Qwen4-35B-A3B discussions](https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions). Mistral: [NemoChonk-Nano discussions](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions). NVIDIA: [developer forums](https://forums.developer.nvidia.com). DeepSeek: [DeepSeek Harness discussions](https://github.com/deepseek-ai/deepseek-harness/discussions). Meta: [SAM 3 issues](https://github.com/facebookresearch/sam3/issues).

## Limits

- This note adds no measurements. It collects results from the first report and Notes 002–008.
- None of these labs reviewed this note or supports this series, and no one paid for it.
- Most results belong to community derivatives (quants, tunes, abliterated builds), not to the labs' own weights.
- Speed figures mix model, quant and engine. Each belongs to the setup in the note that measured it, and some early experiments also used the laptop's second GPU; see each note.
