# Note 006 data

Raw numbers behind [Note 006](../../notes/006-gyro-l-three-settings.md).

- `turns.csv`: one row per request, for every run the note cites. Columns: prompt tokens, tokens read and reused from the conversation cache, generated tokens, prompt read time, decode tok/s, MTP draft counters, wall time, finish reason.
- `runs.json`: the engine arguments and environment from each run's config file, with paths cut to file names. The launcher also adds `--serve` and `--conversation-cache-min-tokens 1024`. The first line of each log is the exact command line.
- `logs/<run>.log`: the engine log of each run, from start to shutdown. `STRATA_DECODE_TIMING=1` prints the `decode timing` lines (ms per step, tokens per step, CPU time, experts on the CPU). `t0` and `t90` also have `STRATA_POOL_PROF=1` (which E- or P-core finished last).
- `medians.py`: recomputes the main table and the long-prompt table from `turns.csv`. Run `python3 medians.py` in this folder.

| Runs | What they compare | Build |
|---|---|---|
| `w0`, `w1`, `w0b`, `w1b` | `--pool-workers 9` against the three settings, run in this order on 14 Dec | unpatched Xolotl, engine 0.1.54 |
| `L0`, `L1` | 255,374-token prompt, KV all in VRAM against `--kv-resident 65536` | patched (cpu2) |
| `R0`, `R2`, `R2b` | adding only `--kv-resident 65536` | patched (gpu8) |
| `C2` | the `R2` settings on the cpu2 build | patched (cpu2) |
| `P1` | the RTX 4060 as a second expert tier | patched (peer) |
| `t0`, `t90` | `--pool-tasks` 30 (automatic) against 90, nine workers | patched |

## The test conversation

Each run restarts the server and sends one conversation to its OpenAI-style chat endpoint, without streaming and without sampling parameters (server defaults). Before the measured requests, up to six 1-token requests trim the source text until the prompt is within 0.08 % of the target length. They are not in `turns.csv`.

- System prompt: *Sen bir oyun deposunda çalışan kodlama ajanısın.* ("You are a coding agent working in a game repository.")
- Turn 1: the source of a private game project, then question 1. The whole request is 48,885–48,886 tokens.
- Turns 2–9: questions 2–9. Before each one, the model's previous answer is added to the conversation, cut to 1,500 characters.
- Every request allows up to 400 generated tokens.

The questions, in Turkish as sent, with an English gloss:

1. *Yukarıdaki kodun yapısını en çok 10 maddede özetle ve en riskli üç işlevi söyle.* Summarise the code's structure in at most 10 points and name the three riskiest functions.
2. *Kaydetme/yükleme akışında hangi alanlar eksik kalabilir? Somut dosya ve işlev adı ver.* Which fields can be missed in save/load? Name files and functions.
3. *Olay (event) sistemi hangi dosyada ve hangi işlevlerle çalışıyor? Kısaca anlat.* Where does the event system live, and which functions run it?
4. *En uzun işlevi bul ve onu üç küçük işleve nasıl bölerdin?* Find the longest function; how would you split it into three?
5. *Rastgelelik (random) nerelerde kullanılıyor ve tekrarlanabilirlik için ne yapılmalı?* Where is randomness used, and what would make it reproducible?
6. *Arayüz (UI) güncelleme kodu hangi durumları tutuyor? Hata ihtimali olan yerleri say.* What state does the UI update code keep? List likely bugs.
7. *Bu kodda bellek sızıntısı ya da sonsuz döngü riski olan yer var mı?* Any risk of a memory leak or an infinite loop?
8. *Oyunun denge (balance) sabitleri nerede tanımlı? Hangilerini ayara açardın?* Where are the balance constants, and which would you expose as settings?
9. *Test yazmak için ilk hangi üç işlevi seçerdin ve neden?* Which three functions would you test first, and why?

The 255K runs (`L0`, `L1`) use the same system prompt and three turns. Their prompt is the same source repeated, each copy headed `// ===== depo kopyasi i (modul_i) =====` ("repository copy i"), cut so that the whole first request is 255,374 tokens. Repeated text may be easier to draft and route than a real 255K codebase.

Tail skip 7 (`STRATA_ROUTE_TAIL_SKIP=7`) was on in every run, so repeating a run does not give the same text.
