---
license: cc-by-4.0
language:
  - en
  - tr
tags:
  - llm
  - local-llm
  - moe
  - benchmark
  - gguf
  - llama.cpp
  - qwen
pretty_name: Single-GPU MoE field report (logs)
---

# Single-GPU MoE field report — logs and protocol

Raw run log, per-task results, and the method behind **"Tasks per hour, not tokens per second"**: a hobbyist field report comparing four open-weight MoE builds as daily coding agents on one RTX 3090 (24 GB).

- **Report (English):** [field-report.md](./field-report.md)
- **Rapor (Türkçe):** [TR.md](./TR.md)
- **GitHub mirror:** https://github.com/90karatinsa/local-moe-field-report

**Disclosure:** the author is not affiliated with the model authors. Signal-2 is published by [agentionai](https://huggingface.co/agentionai); Qwen4-35B-A3B is unsloth's quant. This is one homelab user's report, not an official evaluation.

## What is in here

| Path | Contents |
|---|---|
| `field-report.md` | The full report: setup, method, four result tables, caveats, lessons |
| `TR.md` | Turkish version |
| `tasks/` | The nine agentic task prompts, verbatim |
| `samples/hard5/` | Five hard questions, every model's answer, expected answers, per-answer verdicts |
| `samples/agentic-failures.md` | Every non-perfect agentic cell with the checker's reason |
| `results/agentic-run.log` | Run log (machine-management lines removed, paths replaced) |
| `results/run-notes-tr.md` | Detailed Turkish run note with per-task numbers |
| `results/research-escort-*.md` | The three web-research outputs (the real task) |
| `results/*.out` | Harness stdout for the runs |
| `scripts/speed.py` | The speed script, exactly as run |
| `scripts/PROTOCOL.md` | Task list, scoring rules, harness loop — enough to rebuild |
| `d3_egpu_kiyas.png` | The one comparison figure |

## What this is and is not

It is **n=1 per cell**: one machine, no repeats, no error bars, two engines, three quantization levels. The large model's hard-set and agentic numbers were collected two days before the small one's (same exam, same 1800 s cap). Scores include partial credit, and two timed-out runs still scored 1.0 because the artifacts were complete.

It is **not** a benchmark paper and not an official evaluation of any model. Read it as a direction and as a reusable method: tasks solved per hour + tool steps + one real research task.

## License

Text and tables: CC BY 4.0. Scripts: MIT.
