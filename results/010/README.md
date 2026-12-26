# Note 010 data

Raw numbers behind [Note 010](../../notes/010-hy4.1-flash-3090.md). Run `python3 summarize.py` in this folder (standard library only) to compute the note's tables from these files. [What it does not recompute](#what-summarizepy-does-not-recompute) is listed at the end.

One model, one machine, one run per task: Hy4.1-flash, the IQ3_XXS GGUF from [Xylolabs/Hy4.1-flash-GGUF](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF) (two shards, 64,886,610,944 and 35,640,346,656 bytes; downloaded on 25 December at revision `0ae931e3` and checked against its SHA-256, which starts with `1c9241ef21b96a19` and `8162019e0e7ed4ee`; the repository listed the same hashes on 26 December), on one RTX 3090 24 GB, on 25 December 2026. The exam ran from 15:22:53 to 17:26:41 local time. Every time in `speed/` is in seconds after 15:22:53.

## Coding battery

- `runs.csv`: one row per coding run: setup, task, wall-clock seconds and minutes for the whole unattended session, date (the date the session started). The starting-code and Sonnet rows have no time: the starting code is the commit every run of that task starts from, and Sonnet's code is the cloud reference from Note 005.
- `battery/checks.csv`: one row per check per run: setup, task, check ID, group (`direct` or `follow-on`), kind (`behaviour` or `source`), passed (`1` or `0`). The two Hy4.1-flash runs come from the battery's records of 25 December. The other rows, here and in `runs.csv`, are copied unchanged from [Note 008's data](../008/README.md#coding-battery); we did not rerun them. The battery's evidence strings name functions and fields of the private game's code, so we publish the pass/fail record without them.
- `battery/repairs.csv`: the same battery on copies of its code that we edited after reading the results: one copy for Task 03, three for Task 10. `copy` says what we changed. These are our edits, not the model's.
- `battery/arrivals.csv`: how many units arrived in each Task 10 scenario, and when the last one did (`last_arrival_s`), for the starting code, the model's fix and the three repaired copies. `K01` to `K05` are the check IDs; a check passes only when every unit arrives in all of its scenarios. `K09`, the arrival-time check, uses the reported scenario: every unit within 180 s.
- `battery/damage.csv`: closed doors and intact windows outside the player's building that ended up opened or broken, for each of the ten simulated runs behind `K12`. The battery does not tell the two apart here.
- `battery/own_test_steps.csv`: the model's own Task 10 test, run on its own fix with a different simulation step or a different sequence of random numbers (`random_stream`). `original` is the sequence the test uses.

Check IDs, Task 03 (a scheduled event, 42 checks): `T` schedule and timing; `E` size and strength curves; `K` unit types and mix; `G` where units enter; `S` built on the existing group system; `Y` save, load and resume; `B` the state that holds the next event; `W` the generated world is unchanged; `X` source (parses, version strings untouched, no AI or tool names in added lines, the task's own test exits 0).

Task 10 (units getting stuck, 25 checks): `K` behaviour: the task's scenario and its variants, arrival time, no teleporting, closed doors and intact windows outside the player's building that end up opened or broken (at most 8 over ten simulated runs; the limit is the battery's, and the task allowed breaking doors if the agent chose it knowingly), other callers, determinism, warnings, rules, speeds and the world unchanged; `X` source (parses, the page unchanged, no AI or tool names in added lines, the task's own test exits 0).

## Speed

- `speed/windows.csv`: start and end of the two sessions in seconds after the exam's start. The 37 seconds between them are the scoring of Task 03.
- `speed/requests.csv`: one row per request the engine served during the exam, 138 in all, parsed from the llama.cpp server log. The server's first four requests, a warm-up and the three prompts of sweep row 20, came before the exam and are left out. The log holds no message content; we do not publish it.
  - `request`: running number. `task`: `03` or `10`, by the session the request started and ended in.
  - `start_s`, `end_s`: when the request started and ended. The engine's start time is known to the second, so these can be off by about a second against the other tables; `start_s` is `end_s` minus the log's total time.
  - `prompt_tokens_evaluated`, `prompt_ms`, `prompt_tok_s`: the prompt tokens the engine had to read, without those it still held from the request before, the time that took, and the speed the log gives.
  - `generated_tokens`, `eval_ms`, `decode_tok_s`: the same for the answer. Accepted draft tokens are part of the generated tokens.
  - `context_tokens_end`: tokens in the context when the request ended, answer included. No request was truncated.
  - `draft_generated`, `draft_accepted`: draft tokens proposed and accepted. Empty where the log has no draft line for the request (7 requests).
- `speed/compactions.csv`: the five times the client compacted the context: `summary_request` (the request in `requests.csv` in which the model wrote the summary), the context size before and after by the client's own count, the client's time for the whole compaction, `summary_tokens`, and what the next request had to read. The client does not count its two sizes alike: the one before is close to the engine's (the prompts of the five summary requests had 66,465 to 67,673 tokens), the one after is about 14,000 lower than the prompt the engine read next (25,510 to 27,742).
- `speed/gpu.csv`: both GPUs about every 10 seconds: `seconds`, `task` (empty between the sessions), `gpu` (`1` = the RTX 3090, `0` = the laptop's RTX 4060, which the engine did not use), `memory_used_mib`, `power_w`, `utilization_pct`, `clock_mhz` (the GPU's core clock), `temperature_c`. The first sample is 48 seconds into the exam.
- `speed/temperature.csv`: a second recorder on the same machine, about every 10 seconds: `seconds`, `task`, `cpu_c`, `cpu_w`, `ram_c`, `ssd_c`, `gpu3090_c`, `gpu3090_memory_c`, `gpu3090_fan_pct`, `gpu3090_w`, `gpu4060_c`. It started 583 seconds into the exam, so it misses the 3090's highest reading, which is in `gpu.csv`. One `cpu_w` cell is empty in the recorder's output.
- `speed/sweep.csv`: the settings sweep of the same afternoon, before the exam, read from the engine log. One row per server start: `server_start` (running number within the sweep; the 48K test in `context.csv` ran on an earlier server), `threads`, `cache_lookup` (`graph` = the engine's default, `host` = `LLAMA_MOE_CACHE_IN_GRAPH=0`), `cpu_share` (`--moe-cache-cpu-share`), `cache_mib_3090` and `cache_mib_4060` (size of the expert cache on each card), `ngram_n_max` (`--spec-ngram-mod-n-max`; `0` = no drafting), then the decode time of three requests in milliseconds, two figures from the engine's own statistics, and a `note` where something else differed. The statistics cover batches of up to 8 tokens over the life of that server start, warm-up included: `decode_cache_hit_pct` is the share of expert lookups that hit the card's cache, `decode_uploaded_mib` the experts copied from RAM to the card. They are empty for row 20, which also served the exam. Rows 18 and 19 also served steps of the small-append test, so theirs do not compare directly with the other rows. The three requests, 250 tokens each at temperature 0 with thinking off and no early stop: write a Python class with tests (`code`), a short Turkish story (`story`), and copy a file of small functions with one parameter renamed (`copy`). A 150-token warm-up request before them is left out. One pass per row. Start 13 was used for another check. Row 20 is the server that then ran the exam. Rows 1 to 19 ran with 12 context checkpoints and no minimum spacing, row 20 with 64 and a spacing of 8,192 tokens; row 17 had 18 batch threads (`-tb`), all other rows as many as `threads`.
- `speed/context.csv`: two small tests. `48K`: a chat that starts with a 48,897-token prompt and gets four follow-ups, 400 generated tokens each, on an earlier server start that is not in `sweep.csv` (14 threads, lookup in the graph, 90 % CPU share, a 65,536-token context limit and a 10,747 MiB expert cache). `append`: a chat of about 1,900 tokens that grows by small tool results, 24 generated tokens each (18 threads, lookup on the host). Columns: new prompt tokens the engine had to read, seconds, read speed, generated tokens, decode speed.

The sweep's speeds are all generated tokens divided by the decode time (750 tokens over the three times for the combined figure), and so are those in `context.csv`. The engine's own figure in `requests.csv` leaves the first token out of the count. On the last sweep row that is 27.1 against 27.0 tok/s.

The decode medians leave out requests with fewer than 40 generated tokens. Context sizes are those at the end of the request. "Outside the engine" in the wall-time table is the session time in which the engine was neither reading nor writing: tools, tests, the client, the network, and the engine's own work between requests.

## Server

The exam ran on llama.cpp built from a source tree that differs from tag b13646 in two files (`conversion/qwen.py` and `src/models/nemochonk.cpp`), which this model does not use; the binary itself reports `build 0 (unknown)`. CUDA 13.1, driver 620.70.10, Debian 13 with kernel 6.12. The effective flags, with repeated ones from our launcher merged (the server also listened on 127.0.0.1:8099):

```
LLAMA_MOE_CACHE_IN_GRAPH=0 llama-server -m Hy4.1-flash-IQ3_XXS-00001-of-00002.gguf --device CUDA0 -ngl 99 -cmoe \
  --moe-cache-mib 9728 --moe-cache-cpu-share 0.9 -lm dio -lzm auto --fit off -fa on -c 98304 -np 1 -b 4096 -ub 4096 \
  -t 20 -tb 20 -cram 1536 --checkpoint-min-step 8192 --ctx-checkpoints 64 \
  --spec-type ngram-mod --spec-ngram-mod-n-match 16 --spec-ngram-mod-n-min 4 --spec-ngram-mod-n-max 7 \
  --temp 0.9 --top-p 1.0 --top-k 0 --min-p 0 --jinja --metrics -lv 4
```

`8192` is the default of `--checkpoint-min-step` in this version. Over the life of this server, in batches of up to 8 tokens, the expert cache counted 41,989,149 hits and 23,746,499 misses, 21,343,941 of them computed on the CPU, and the engine uploaded 5,962,464 MiB of experts to the card (larger batches: 419,404 MiB more).

## What summarize.py does not recompute

- The battery itself. The tasks, the battery and the code under test are private; `checks.csv`, `repairs.csv`, `arrivals.csv` and `damage.csv` are the battery's output, `own_test_steps.csv` holds pass or fail by exit code, and `runs.csv` takes the session times from the session logs, which are not published.
- The parsing of the server log into `requests.csv`, `sweep.csv` and `context.csv`. As a check on the first one, the sums of its evaluated, generated, draft and accepted tokens equal the change in the server's own counters between the start and the end of the exam.
- The GPU and temperature samples: the script prints means and maxima of what the recorders wrote.
- The server's settings, the model's files and the machine's description: they come from the machine, not from this folder.
- The expert-cache totals (the counters are quoted under [Server](#server)), the memory and free RAM after loading, the loading time and the number of tokens that matched after a compaction: they come from the server log and the machine.
- The counts about the model's behaviour (tool calls, failed calls, argument length, added lines, the 13 of 39 team cases) and the times quoted from its reports: they come from the session logs and the code it wrote, which are not published.
