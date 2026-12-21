# Note 007 data

Raw numbers behind [Note 007](../../notes/007-qwen4-gyro-l-3090.md). Run `python3 summarize.py` in this folder to recompute the note's tables and ratios from these files. [What it does not recompute](#what-summarizepy-does-not-recompute) is listed at the end.

## Coding battery

- `runs.csv`: one row per coding run: setup, task, wall-clock seconds and minutes for the whole unattended session, date. The starting-code and Sonnet rows have no time: the starting code is the commit every run of that task starts from (Task 03 and Task 10 start from different commits), and Sonnet's code is the cloud reference from Note 005.
- `battery/checks.csv`: one row per check per run, including the starting code and Sonnet's code: setup, task, check ID, group (`direct` or `follow-on`), kind (`behaviour` or `source`), passed (`1` or `0`). Sonnet's rows are from a fresh battery run on 15 December, with the same scores as in Note 005. The battery's evidence strings name functions and fields of the private game's code, so we publish the pass/fail record without them.
- Two setups in both files are not model runs (two rows in `runs.csv`, 84 in `checks.csv`): `Qwen4 Gyro-L run 2 with the hour check fixed by hand` (a copy of run 2's Task 03 code with one comparison changed by us, `Math.floor` on the hour) and `Qwen4 Gyro-L run 1 with the last event number saved by hand` (a copy of run 1's Task 03 code that keeps the number of the last event in the save and checks it in the scheduler, three changed lines, as Flash-Next did; the task had left saving the event's state itself for a later part). We made both after reading the failures and scored them with the same battery on 15 December, to measure how much of each run's score one bug cost; the unchanged code scored 8 and 34 again in the same session.

Check IDs, Task 03 (a scheduled event, 42 checks): `T` schedule and timing, checked with a clock that advances in fractions of an hour; `E` size and strength curves, including team-size scaling; `K` unit types and mix; `G` where units enter; `S` built on the existing group system (warning, timing, dispersal, the ordinary group unchanged on other days); `Y` save, load and resume; `B` the state that holds the next event, repeatability, no unseeded random calls; `W` the generated world is unchanged; `X` source (parses, version strings untouched, no AI or tool names in added lines, the task's own test exits 0).

Task 10 (units getting stuck, 25 checks): `K` behaviour: the task's scenario and its variants, arrival time, no teleporting, closed doors and intact windows outside the player's building that end up opened or broken (at most 8 over ten simulated runs; the limit is the battery's, and the task allowed breaking doors if the agent chose it knowingly), other callers of the changed pathfinding, determinism, warnings, rules, speeds and the world unchanged, frame cost; `X` source (parses, the page unchanged, no AI or tool names in added lines, the task's own test exits 0).

## Speed

- `speed/measure_runs_15dec.jsonl`: every run of our measuring script on 15 December. Each line has the engine arguments and environment (paths cut to file names) and the results: `kisa_tok_s` short-prompt decode (the median of three runs after a warm-up; the script stores only the median); `igne_*` the 20K needle test (prompt tokens, prefill tok/s, decode tok/s, whether the answer contains the planted code, finish reason, the first 300 characters of the answer); `ajan_*` the agent prompt (prompt tokens, first read in seconds, decode tok/s, and the same for the follow-up); `tr1`–`tr4` four Turkish answers, first 1,500 characters. The agent answers are removed: they quote the private codebase. The two Flash-Next runs at 10:31 and 10:33 used an earlier version of the script, whose needle prompt had no unique prefix and was 26 tokens shorter.
- `speed/engine_startup_15dec.txt`: the first 31 lines of the Qwen4 Gyro-L engine's console on 15 December: expert loading, the GPU expert cache (10,240 experts, 12.34 GiB), the 262,144-token context, and the 18 HTTP 400 replies to effort `medium` before our proxy mapped it to `high`.
- `speed/coding_requests.csv`: one row per finished request in the two Qwen4 Gyro-L coding runs (125 and 181 rows, plus one `warmup` and one `check` row from before the runs), parsed from the engine's console log by `parse_engine_log.py`. Columns: run, prompt tokens, tokens read, read time, generated tokens, total time, decode tok/s, finish reason, name of the last tool call, thinking limit. The prompt columns are empty when the engine printed no read-progress line for a request; it prints none for short reads, where most of the prompt was already in the conversation cache. The console log itself is not published: it shows tool-call arguments from the private codebase.
- `speed/flash-next_coding_requests_13dec.csv`: one row per request in Flash-Next Gyro-L's 13 December coding runs, from the engine's `/metrics` request history: task, prompt tokens, tokens read, prompt time, generated tokens, decode time and tok/s, finish reason, MTP drafts offered and accepted. Rows marked `before run` are our checks before the session started.

## Turkish

- `turkish/gsq_base_answers.json`, `turkish/gsq_lora_answers.json`: the ten prompts and the answers from GSQ-RCO without and with the Turkish LoRA.
- `turkish/blind_pairs.txt`: the pairs as the reviewer saw them, A and B in random order. `turkish/blind_key.json` maps A/B back.
- `turkish/blind_review_tr.md`: the review, in Turkish. `turkish/blind_review_mapped.csv` is our transcription of its counts and scores, mapped through the key.
- `turkish/run_prompts.py`, `turkish/run_prompts_english_rule.py`: the scripts that sent the prompts.
- `turkish/english_rule_system_note.txt`, `turkish/gyro-l_english_rule_answers.json`: the English-reply note our proxy appends to the system prompt, and Gyro-L's answers to the same ten prompts with it.

## Config

- `config/q4g_build.bat`: the Xolotl build for Qwen4's geometry.
- `config/strata-qwen4-gyrol.json`, `config/run-qwen4-gyrol.bat`: the Gyro-L server config and launcher. The draft-vocabulary folder name in the config was renamed on 21 December 2026; the file name and settings are unchanged.
- `config/tok_fix.py`: sets the pack's pre-tokenizer to `qwen35`. It edits the file in place.
- `config/qwen4-gsq-llamacpp.json`: the llama.cpp settings for GSQ-RCO.
- Our MTP draft vocabulary from Note 002, `draft_vocab_latin_tr.bin`, is not published: 65,884 little-endian uint32 token IDs, SHA-256 `f8ead2f8deac4ae2fd93eac6dd388c4dbe36f9478982d3d8e9b2f4a98d07b0f4`. Its first 62,102 IDs are Strata's `draft_vocab_latin.bin` in the same order. The other 3,782 are the tokens that appeared at least twice in Turkish lines of our own notes and were not in Strata's list, sorted by ID: 3,710 Latin-script (804 with Turkish letters), 62 with no letters, 9 parts of a multi-byte character and 1 Greek. Because they come from private text, we keep the file private. To build a similar list, append tokens counted on your own Turkish text to Strata's file and pass it with `--mtp-draft-vocab`.
- `config/draft_vocab_stats.py`: counts a draft vocabulary's tokens by script and by Turkish letters. It needs `tokenizer-compat/vocab.json` from [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), which is not included here.

## What summarize.py does not recompute

- The battery itself. The tasks, the battery and the code under test are private; `checks.csv` is the battery's output, and `runs.csv` takes its times from the session logs, which are not published.
- The three short-prompt runs behind each median: only the median is stored.
- The reviewer's counts and scores: `blind_review_mapped.csv` is our transcription of `blind_review_tr.md`, which you can check against it.
- Expert placement, VRAM and context limit: read them in `engine_startup_15dec.txt`.
- The draft vocabulary counts: our list is not published, so its counts cannot be checked from this folder; `config/draft_vocab_stats.py` counts the default list and Strata's.

The measuring script is not published either: its agent prompt is a captured Claude Code request from a session on the private game codebase.

## Field names

Raw files keep our original Turkish field names and log markers. `etiket` run label, `sonuc` result, `cevap` answer, `sure` time, `kisa` short prompt, `igne` needle prompt, `ajan` agent prompt, `istem` prompt, `soguk` cold (first read), `devam` follow-up (warm cache), `okuma_sn` read seconds, `dogru` correct, `bitis` finish reason, `tok_s` tokens per second.
