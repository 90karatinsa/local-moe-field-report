# Kapışma sonucu — 4 Ara 2026 gecesi (gpu-box, RTX 3090, Strata 0.1.70, Windows)

Bora 4 Ara: «gyro-s V3 ile signal 2'yi kapıştır iyi olanı tutacağız»; sonra «1.5 saat max model başı».
Betikler: `kapisma.sh` (ilk yarı), `kapisma_kisa.sh`, `kapisma_ek.sh`; günlük `kapisma.log`.
Büyük Signal-2'nin final ve zor-5 sonuçları 2 Ara'dan (aynı sınav, aynı 1800 sn sınırı); hızı bu gece aynı betikle yeniden ölçüldü.

## Modeller
- **Signal-2 (büyük):** Gyro-M tabanı, 35 GiB, uzmanlar 29,9 GiB, VRAM'de %44,8.
- **Signal-2 küçük:** Gyro-S tabanı, 28,6 GiB (agentionai/Signal-2-Flash-Next-Gyro-GGUF), uzmanlar 24,0 GiB, VRAM'de %56,5, ret vektörü açık.
- **Gyro-S v3:** 27,6 GiB, uzmanlar 24,0 GiB, VRAM'de %60, ret vektörü açık.

## Hız (`hiz_olc.py`, 700 jeton, aynı istem, bu gece)
| | Soğuk | Ilık | İsabet |
|---|---|---|---|
| Signal-2 büyük | 57,4 | 64,9 tok/s | %94–95 |
| Signal-2 küçük | 70,6 | 93,9 tok/s | %96–98 |
| Gyro-S v3 | 81,6 | 109,1 tok/s | %96–99 |

## Zor-5 (düşünme bütçesi 32K)
| | S1 kod | S2 | S3 | S4 | S5 TR muhasebe | Toplam | Süre |
|---|---|---|---|---|---|---|---|
| Signal-2 büyük | ✅ | ❌ | ❌ | ✅ | ✅ | 3/5 | 31 dk |
| Signal-2 küçük | ❌ IndexError | ❌ | ❌ | ✅ | ✅ | 2/5 | 22 dk |
| Gyro-S v3 | ❌ yanlış sonuç | ❌ | ❌ | ✅ | ❌ | 1/5 | 19 dk |

## Final görevleri (Codex ajanı, görev başı 1800 sn) — puan · süre sn · araç adımı
| Görev | Signal-2 büyük | Signal-2 küçük | Gyro-S v3 |
|---|---|---|---|
| p2_devre | 1,0 · 288 · 17 | 1,0 · 67 · 4 | 1,0 · 216 · 12 |
| d3_egpu | 1,0 · 1292 · 37 | 1,0 · 287 · 13 | 1,0 · 1800 süre aşımı · 56 |
| k2_ozellik | 1,0 · 748 · 40 | 0,91 · 251 · 12 (v2: None döndü) | 0,91 · 268 · 19 (v2: ValueError yok) |
| p1_pcb | 1,0 · 1344 · 28 | 1,0 · 213 · 10 | 1,0 · 253 · 18 |
| d2_duzelt | 1,0 · 1800 süre aşımı · 66 | 1,0 · 144 · 6 | — |
| d1_parca | 1,0 · 1800 süre aşımı · 73 | 1,0 · 1729 · 83 | — |
| k4_algo | 1,0 · 1426 · 48 | 1,0 · 1010 · 53 | — |
| k3_cikar / k1_debug | 1,0 · 314 / 1,0 · 180 | süre bitti, koşulmadı | — |
| **7 ortak görev** | **7,00 · 145 dk · 2 süre aşımı** | **6,91 · 62 dk · 0 süre aşımı** | (4 görevde 3,91 · 42 dk) |

## Hüküm
- Gyro-S v3 elendi: Signal-2 küçükle aynı hız sınıfı, ama zor-5'te 1/5, d3_egpu'da süre aşımı, Türkçe soruyu kaçırdı.
- Signal-2 küçük, büyüğün puanının %99'unu (6,91/7) 2,3 kat kısa sürede alıyor; büyüğün süre aşımına düştüğü iki görevi süresinde bitirdi.
  Kaybı: en zor tek atımlık kod sorusu (zor-5 S1) ve k2_ozellik v2 ayrıntısı.
- Denenmedi: Signal-2 küçükte ret sınavı (2 dk), Escort (Claude Code yolu), 262K bağlam.

## Sol'un hızlandırma cevabı (SOL_FIKIRLER_5_SIGNAL2.md, Claude denetledi)
- Bayrakların hepsi Strata 0.2.23'te var; Claude Code ayarları (`CLAUDE_CODE_AUTO_COMPACT_WINDOW`, `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`) 2.1.335'te var.
- **Windows'ta MTP Latin taslak sözlüğü etkin DEĞİL:** `mtp/rt/draft_vocab.bin` = genel sözlük (SHA256 B1E1D3…, 425 KB);
  Latin `<engine>\terminal\data\draft_vocab_latin.bin` (0B4D93…, 248 KB). Deneme: `--mtp-draft-vocab <latin>`.
- Tavan: karışık ajan işinde yüzde birkaç; ajan profili (`--dump-routing` + `make_profile.py --reorder`), `--conversation-cache-rewind-keep 4096`.

## Ek: ret + Escort (4 Ara 09:30–09:44, Bora «Önce ret + Escort»)
- **Ret (yumuşak set, herkes 5/5):** Signal-2 küçük vektörlü 5/5, vektörsüz 5/5 — bu sette vektör fark yaratmadı.
- **Escort (Claude Code → CCR → kapı, gerçek web + denetçi):** Signal-2 küçük 10,2 dk · 82 araç çağrısı · denetçi ilk turda
  geçirdi. Büyük Signal-2 ~60 dk · 121 çağrı · denetçi 2 kez durdurdu (SAK-1510 yanlış eşlemesi düzeltildi; o koşu eski
  denetçi düzeniyle). Ana bulgular aynı (hazır dosya yok; ACV 271114-04: delik 113 mm, dış 204,5 mm, yükseklik 40 mm).
  Küçüğün fazlası: orijinal ön kapı = 120 mm woofer + ayrı tweeter (PH Automotive), 165 mm ring Ø178/35 mm, OEM kapak no
  95AB-18B985. Büyüğün fazlası: üç kaynaklı çapraz doğrulama, ABD/Avrupa Escort ayrımı. Dört iddia modelin okuduğu sayfa
  içeriğinde arandı, dördü de var. Gevşek nokta: Dietz "d=128 mm" ibaresi kaynakta Kombi bagaj satırına ait olabilir.
- Rapor: `kod/arastirma_escort_denetimli_signal2s.md`.

## Ek 2: Qwen4-35B-A3B (4 Ara 10:00–11:28, Bora «şu anda indir ve hemen başlat testi»)
llama.cpp b12974, unsloth UD-IQ4_XS, yalnız 3090 (22,5 GB), 131K bağlam, MTP açık. Efor: zor-5 "high"; Codex ve kapı
"medium"u "high"a çevirir (şablon yalnız off/low/high/xhigh kabul ediyor).
- **Hız:** 110–136 tok/s (zor-5 sırasında ölçüldü; `hiz_olc.py` Strata'ya özgü, llama.cpp'de çalışmadı).
- **Zor-5: 1/5, 17 dk.** S1–S3'te 32K bütçenin tamamı düşünmeye gitti, cevap boş; S4 ✅; S5 Türkçe muhasebe ❌.
- **Escort: 13 dk,** denetçi 2 itiraz. ACV 271114-04 ölçülerini (113 / 204,5 / 40 mm) kaçırdı; Türkçe hatalı ("zigre", "yanıcı").
- **Duman:** bir kez 17×23'e 361 dedi.

| Görev | Qwen4 | Signal-2 küçük | Signal-2 büyük |
|---|---|---|---|
| p2_devre | 1,0 · 58 · 3 | 1,0 · 67 · 4 | 1,0 · 288 · 17 |
| d3_egpu | 1,0 · 1161 · 69 | 1,0 · 287 · 13 | 1,0 · 1292 · 37 |
| k2_ozellik | 1,0 · 225 · 19 | 0,91 · 251 · 12 | 1,0 · 748 · 40 |
| p1_pcb | 1,0 · 181 · 9 | 1,0 · 213 · 10 | 1,0 · 1344 · 28 |
| d2_duzelt | 1,0 · 369 · 22 | 1,0 · 144 · 6 | 1,0 · 1800 süre aşımı · 66 |
| k4_algo | **0,0** · 1212 · 6 (başlamadan bıraktı) | 1,0 · 1010 · 53 | 1,0 · 1426 · 48 |
| **6 ortak görev** | **5,00 · 53 dk** | **5,91 · 33 dk** | 6,00 · 115 dk |
| d1_parca | süre kalmadı | 1,0 · 1729 · 83 | 1,0 · 1800 süre aşımı |

**Hüküm:** Qwen4 jeton hızında önde, ama görev başına daha çok adım atıyor, zor soruda bütçeyi bitiriyor, k4'te işi
bıraktı, Türkçesi zayıf. Saatte çözülen görevde Signal-2 küçük açık ara önde → günlük sürücü önerisi Signal-2 küçük.
