<p align="center"><img src="../assets/note-002-gyro-l.png" alt="50 GiB of weights, one 24 GB card. Gyro-L decode on one RTX 3090, Windows: 15 to 83 tok/s, one change at a time. 24 GB Field Notes 002" width="100%"></p>

# 50 GiB of weights, one 24 GB card
### Gyro-L (Qwen3.8-Flash-Next) on one RTX 3090 under Windows, one change at a time

*8 December 2026 · n=1 · A direction, not a measurement.*

> **Update (14 Dec 2026):** [Note 006](006-gyro-l-three-settings.md) replaces our nine-worker CPU pool with three Xolotl settings: 65 → 81 tok/s on warm follow-ups at 48K context, with the plain Gyro-L file.

The [Gyro-L card](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF) lists Gyro-L for 64 GB unified-memory machines and an RTX 5090. It lists nothing for a 24 GB card. On Windows, the user in [discussion #12](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF/discussions/12) got 20–30 tok/s and our first run gave 15. This note is the path from 15 to 83. It was also posted to the model's [discussion #17](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF/discussions/17).

## Setup

- One RTX 3090 24 GB on OCuLink (PCIe x4, ~6.7 GB/s measured).
- 64 GB DDR5, Windows (WDDM).
- File: `Qwen3.8-Flash-Next-Gyro-L-abliterated-TQ3_0-noPLE.gguf` (huihui-ai's abliteration, quantized by AgentionAI; same tensor types as Gyro-L).

## Decode, one change at a time

3 prompts × 2,500 generated tokens, temperature 0.6, batch 1, tok/s:

| Step | Change | Decode |
|---|---|---:|
| 0 | Strata Terminal 0.1.70 engine, experts in RAM | 15.4 |
| 1 | `STRATA_VERIFY_DEVICE_HITS=0` | 30.8 |
| 2 | MTP draft: `--mtp rt --spec 3 --spec-min-p 0.5` | 40.3 |
| 3 | [Xolotl](https://github.com/Indras-Mirror/Xolotl) engine, same flags | 70.3 |
| 4 | Draft vocabulary extended with Turkish-letter tokens (65,884 tokens; we work in Turkish) | 75.6 |
| 5 | `STRATA_ROUTE_TAIL_SKIP=7` (**lossy**, see below) | 87.8 |
| 6 | Same, 160K context (fewer expert slots on the GPU) | 82.9 |

**Why step 3 mattered here:** after the first request, the 0.1.70 engine sent most expert misses over the x4 link (`pcie_frac` rose to 0.75). Xolotl computes the misses on the CPU instead. With a narrow PCIe link, that was the biggest single gain.

**Tail skip costs** (against tail skip 0): mean KL 0.0041, 0.31 at the worst position, top-1 97.9 %. Without tail skip the same setup does 74.1 tok/s. With it, output is not repeatable even at temperature 0, because the skipped experts depend on the cache state. Single-run quality tests need repeating.

## Long context

- At 229,376 context (GPU reserve lowered to 100 MiB, expert slots unchanged at ~7,000), a 204,556-token prompt was read in 152 s (~1,345 tok/s), and a needle in the middle was found.
- At 160K context, a 153K-token needle test passed: prefill 1,348 tok/s, decode 64 tok/s at that depth.

## What did not help

- RTX 4060 8 GB as a second GPU (peer): best 63.6 tok/s. Synchronizing every layer cost more than the card gave.
- DFlash2 draft: 0 drafts on Gyro-L.
- Spec 2 / 4 / 6: no gain over 3.

## Real use

Since 7 December it has worked as an unattended coding agent (Claude Code desktop through a local router) on a mid-size JavaScript codebase, overnight and during the day, and finished several tasks.

## What we did NOT test

- Quality of the tail-skip profile on our task sets. The numbers above are speed and KL only.
- Decode speed at 224K context. Only the long-prompt read was measured there. *Later measured in [Note 006](006-gyro-l-three-settings.md#long-prompts-when---kv-resident-costs-time): 73–93 tok/s after a 255K prompt, on our patched build.*
- Any other card, OS or engine version.

## Support the people in this report

- **AgentionAI** (Gyro format and the Gyro-L files): [GitHub Sponsors](https://github.com/sponsors/agentionai) · [Buy me a coffee](https://buymeacoffee.com/agentionai)
- **huihui-ai** (the abliteration): [GitHub Sponsors](https://github.com/sponsors/huihui-ai)
- **Indras-Mirror** (Xolotl engine): [GitHub Sponsors](https://github.com/sponsors/Indras-Mirror)
- **Niko1221** (Strata): [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy me a coffee](https://buymeacoffee.com/strataengine)

⧗ The bottleneck moved.
