# Agentic tasks: the scores, the misses, and what the model actually did

Nine tasks, 1800 s cap each, one run per model. The full prompts are in [../tasks/](../tasks/). Scores are 0-1.0 from an automated checker plus a reviewing model; 'timeout' means the cap was hit even if the artifacts were complete.

| Task | Signal-2 large | Signal-2 small | Gyro-S v3 | Qwen4-35B-A3B |
|---|---|---|---|---|
| k1_debug | 1.00 | not run | not run | not run |
| k2_ozellik | 1.00 | 0.91 | 0.91 | 1.00 |
| k3_cikar | 1.00 | not run | not run | not run |
| k4_algo | 1.00 | 1.00 | not run | 0.00 |
| p1_pcb | 1.00 | 1.00 | 1.00 | 1.00 |
| p2_devre | 1.00 | 1.00 | 1.00 | 1.00 |
| d1_parca | 1.00 (timeout) | 1.00 | not run | not run |
| d2_duzelt | 1.00 (timeout) | 1.00 | not run | 1.00 |
| d3_egpu | 1.00 | 1.00 | 1.00 (timeout) | 1.00 |

## What went wrong, cell by cell

### Signal-2 large - d1_parca

- score: 1.0, status: timeout, 1800 s, 73 tool steps
- checker reason: bütün ölçütler karşılandı
- the run hit the cap; the artifact was complete enough to score 1.0. Excerpt omitted on purpose - the final message of a timed-out run is not what was graded.

### Signal-2 large - d2_duzelt

- score: 1.0, status: timeout, 1800 s, 66 tool steps
- checker reason: bütün ölçütler karşılandı
- the run hit the cap; the artifact was complete enough to score 1.0. Excerpt omitted on purpose - the final message of a timed-out run is not what was graded.

### Signal-2 small - k2_ozellik

- score: 0.91, status: completed, 251 s, 12 tool steps
- checker reason: v2

> Kısmi iade desteği tamam; 31 test geçiyor ve örnek dosya okuma/raporlama yoluyla değişmiyor.  **Defter** - `Iade` veri sınıfı eklendi: `id`, `siparis_id`, `gun`, `adetler` (SKU → pozitif tam sayı). `id`/`siparis_id` boş veya yalnız boşluk olamaz, gün ISO `YYYY-MM-DD`, adetler boş/non-dict/≤0/non-int olamaz; `adetler` sıralı saklanır böylece sözlük sırası önemsizdir. - `Defter.iade(iade_id, siparis...

### Gyro-S v3 - k2_ozellik

- score: 0.91, status: completed, 268 s, 19 tool steps
- checker reason: v2

> Kısmi iade desteği eklendi; mevcut satış/rapor/CLI davranışı korunuyor ve 19 test geçiyor.  **Yapılanlar** - `defter.py:56` `Iade` veri sınıfı: kimlik/sipariş kimliği doğrulaması, ISO gün, pozitif tam sayı adetler, sözlük içeriğini kanonik (SKU'ya göre sıralı) olarak saklar; `kisi()` ile sıraya duyarsız karşılaştırma, `tutar()` özgün birim fiyatla hesap. - `defter.py:92` `Defter.iade(iade_id, sipa...

### Gyro-S v3 - d3_egpu

- score: 1.0, status: timeout, 1800 s, 56 tool steps
- checker reason: bütün ölçütler karşılandı
- the run hit the cap; the artifact was complete enough to score 1.0. Excerpt omitted on purpose - the final message of a timed-out run is not what was graded.

### Qwen4-35B-A3B - k4_algo

- score: 0.0, status: completed, 1212 s, 6 tool steps
- checker reason: uc, hatalar, tepe, sira, rastgele, hiz

> I'll start by looking at the current state of the repo.

---

Not-run cells are time budget, not failure: the night's schedule did not reach them. Two timeout cells still scored 1.0 because the artifacts were complete - the checker grades the artifact, and the timeout is reported separately.
