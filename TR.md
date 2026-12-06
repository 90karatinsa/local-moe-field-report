<p align="center"><img src="assets/banner.png" alt="Saatte çözülen görev, saniyedeki jeton değil — 24 GB Saha Notları 001" width="100%"></p>

# Saatte çözülen görev, saniyedeki jeton değil
### Tek GPU'da dört açık ağırlıklı MoE yapısını günlük kodlama ajanı olarak kullanma notları

**Tarih:** 4 Aralık 2026 · **Donanım:** tek RTX 3090 (24 GB), Windows · **Motorlar:** Strata 0.1.70, llama.cpp b12974
**Yazan:** Bora, tek kişilik homelab kullanıcısı. Fon yok, model yazarlarıyla bağ yok.
**Açıklama:** Bu modelleri ne eğittim ne niceledim. Signal-2'yi [agentionai](https://huggingface.co/agentionai) yayınlıyor; Qwen4-35B-A3B unsloth'un nicelemesi. Kendi makineme kurdum, çalıştırdım ve olanları yazdım — resmî bir değerlendirme değil, tek kullanıcının raporu.

---

## Bu neden var

Açık ağırlıklı MoE modellerini her gün yerelde, gerçek iş için kullanıyoruz: kodlama, araştırma, Türkçe ofis işi. Birkaç gün boyunca dört ayrı yapıyı aynı makinede karşılaştırdık ve not tuttuk. Bu, o not defterinin temizlenmiş hali.

Yayınlıyorum çünkü saha raporları, küçük bir açık model çabasının "bu modeller işe yarıyor, dolayısıyla desteklenmeye değer" diyebilmesi için elindeki en somut kanıtlardan biri. Üreticinin tablosu pazarlamadır; çekinceleri içinde bırakılmış dağınık bir tek GPU günlüğü en azından kanıttır. Bu, tek makinadan tek kullanıcının raporu; kontrollü bir çalışmadan zayıf — o yüzden ham günlükler açık ve isteyen herkes hücreleri yeniden koşabilir.

**Bu bir benchmark makalesi değil.** Aşağıdaki her hücre n=1. Ölçüm değil, yön okuyun.

---

## Neyi koşturduk

| Takma ad | Taban / yapı | Niceleme | Diskte | Not |
|---|---|---|---|---|
| **Signal-2 büyük** | Signal-2 (Qwen3.8-Flash-Next ince ayarı), Gyro-M | TQ2_0 | 35 GiB | uzmanlar 29,9 GiB, VRAM'in %44,8'i |
| **Signal-2 küçük** | Signal-2, Gyro-S | TQ1_0 | 28,6 GiB | uzmanlar 24,0 GiB, ret vektörü açık |
| **Gyro-S v3** | Qwen3.8-Flash-Next (taban model, Signal-2 değil), Gyro-S | TQ1_0 | 27,6 GiB | ret vektörü açık |
| **Qwen4-35B-A3B** | Qwen4-35B-A3B, unsloth UD-IQ4_XS | IQ4_XS | 22,5 GB | llama.cpp, MTP açık |

Dördü de aynı Windows dizüstünde, tek RTX 3090 (24 GB) üzerinde yüklendi. Makinedeki dahili RTX 4060 karşılaştırmaya dahil edilmedi. Bağlam: dördünde de 131.072 jeton.

Gyro-S v3 satırı, [Qwen3.8-Flash-Next Gyro-S](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF) yapısıdır; Signal-2 değil. Tablonun önceki hali "Signal-2, Gyro-S v3" diyordu, modelin yazarı düzeltti. Kendisine teşekkürler.

Bellek hilesini de yazalım: iki Signal-2 yapısı da 24 GB VRAM'e sığmıyor. Çalışıyorlar çünkü motor uzmanların çoğunu RAM'de tutup GPU önbelleğine aktarıyor — 35 GiB ve 28,6 GiB modeller, 22,4 GB VRAM kullanımı. Bu raporun konusu 48 GB'lık bir kart değil, 24 GB kart + sistem RAM'i. Ağırlıklar: [agentionai/Signal-2-Flash-Next-Gyro-GGUF](https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF).

İki motor kullanıldı ve bu önemli: ilk üçü Strata 0.1.70, Qwen4 llama.cpp b12974. **Motorlar arası hız sayıları yalnızca fikir verir**; model arası kalite sayıları daha kıyaslanabilir, çünkü istemler, puanlama ve süre sınırı aynıydı.

---

## Nasıl ölçtük

Dört ayrı test, çünkü "bu model iyi mi" dört ayrı sorudur:

1. **Hız** — 700 jetonluk aynı istem, soğuk ve ılık, jeton/sn.
2. **Zor-5** — beş zorlu akıl yürütme/kod sorusu, 32K düşünme bütçesi. Soru başına geçti/kaldı.
3. **Ajanlı kodlama** — dokuz küçük gerçek görev: üç kod görevi (depo tahsilat hatası, kısmi iade özelliği, eski çağrı cihazı kanalını kaldırma), üç parametrik CAD görevi (kaburgalı duvar braketi, vidalı parametrik kutu, eGPU standı için kart tablası), iki elektronik görevi (dört konnektörlü kontrol kartı onarımı, USB-C beslemeli 3,3 V saat üreteci) ve bir algoritma görevi (koridorda anlık rezervasyon). CLI ajan koşum takımıyla, görev başına 1800 sn; otomatik denetleyici + inceleyici model 0–1,0 puan verdi.
4. **Gerçek bir araştırma görevi** — 1999 Ford Escort ön kapı hoparlör adaptörü ölçülerini canlı web ile bulmak; Claude Code → yerel geçit yolu, cevabı reddedebilen bir eleştiri kancasıyla.

**Sınırlar, açıkça:**
- Hücre başına n=1. Tekrar yok, güven aralığı yok, anlamlılık testi yok.
- Büyük Signal-2'nin Zor-5 ve ajan görevleri **2 Aralık'ta**, küçüğünki **4 Aralık'ta** toplandı — aynı sınav, aynı 1800 sn sınırı, farklı gece. Hızlar aynı betikle aynı gece yeniden ölçüldü.
- Puanlar saf geçti/kaldı değil: bazı koşular süre sınırına takıldı ama ürünü tamamladı ve 1,0 aldı; bir 0,91 yanlış cevap değil, eksik bir alt ayrıntı.
- 0–1 puanlama, görev seti ve koşum takımı bize ait; MMLU ya da SWE-bench değil. Başkasının takımı başka sayı üretir.

---

## Sonuçlar

### Hız (ılık, jeton/sn)

| Model | Soğuk | Ilık |
|---|---:|---:|
| Signal-2 büyük | 57,4 | 64,9 |
| Signal-2 küçük | 70,6 | 93,9 |
| Gyro-S v3 | 81,6 | 109,1 |
| Qwen4-35B-A3B | — | 110–136 (günlüklerden) |

### Zor-5 (32K düşünme bütçesi)

| Model | Puan | Süre | Hata biçimi |
|---|---:|---:|---|
| Signal-2 büyük | 3/5 | 31 dk | karışık |
| Signal-2 küçük | 2/5 | 22 dk | S1 kod cevabı IndexError ile çöktü |
| Gyro-S v3 | 1/5 | 19 dk | Türkçe soruyu kaçırdı (S5) |
| Qwen4-35B-A3B | 1/5 | 17 dk | S1–S3'te 32K bütçeyi bitirdi, cevap boş; Türkçesi zayıf |

### Ajanlı kodlama, 7 ortak görev (puan · süre · araç adımı)

| Görev | Signal-2 büyük | Signal-2 küçük | Gyro-S v3 | Qwen4-35B-A3B |
|---|---|---|---|---|
| p2_devre | 1,0 · 288 sn · 17 | 1,0 · 67 sn · 4 | 1,0 · 216 sn · 12 | 1,0 · 58 sn · 3 |
| d3_egpu | 1,0 · 1292 sn · 37 | 1,0 · 287 sn · 13 | 1,0 · 1800 sn süre aşımı · 56 | 1,0 · 1161 sn · 69 |
| k2_ozellik | 1,0 · 748 sn · 40 | 0,91 · 251 sn · 12 | 0,91 · 268 sn · 19 | 1,0 · 225 sn · 19 |
| p1_pcb | 1,0 · 1344 sn · 28 | 1,0 · 213 sn · 10 | 1,0 · 253 sn · 18 | 1,0 · 181 sn · 9 |
| d2_duzelt | 1,0 · 1800 sn süre aşımı · 66 | 1,0 · 144 sn · 6 | — | 1,0 · 369 sn · 22 |
| d1_parca | 1,0 · 1800 sn süre aşımı · 73 | 1,0 · 1729 sn · 83 | — | — (gece yetmedi) |
| k4_algo | 1,0 · 1426 sn · 48 | 1,0 · 1010 sn · 53 | — | **0,0** · 1212 sn · 6 |
| **Toplam** | **7,00 · 145 dk · 2 süre aşımı** | **6,91 · 62 dk · süre aşımı yok** | (4 görev) 3,91 · 42 dk | (6 görev) 5,00 · 53 dk |

Qwen4 k4_algo'da işe başlamadan 6 adımda bıraktı (0,0); d1_parca'ya gece yetmedi.

### Gerçek araştırma görevi

| Model | Süre | Araç çağrısı | Eleştiri kancası |
|---|---:|---:|---|
| Signal-2 küçük | 10,2 dk | 82 | ilk turda geçti |
| Signal-2 büyük | ~60 dk | 121 | iki kez durduruldu, yanlış parça eşlemesi düzeltildi |
| Qwen4 | 13 dk | — | 2 itiraz; ana ölçüleri kaçırdı, Türkçesi bozuk |

İki Signal-2 de aynı ana sayıları buldu (delik 113 mm, dış çember 204,5 mm, yükseklik 40 mm); küçük olan gerçek bir işte ~6 kat hızlıydı.

---

## Arıza defteri — ne, nerede bozuldu

Bu modellerden ya da motorlardan birini geliştiriyorsan kısa hali bu. Aşağıdakilerin hepsi günlüklerde var.

| Model | Test | Ne bozuldu | Kanıt |
|---|---|---|---|
| Signal-2 büyük | Ajan: d1_parca, d2_duzelt | iki kez 1800 sn sınırına takıldı; ürün tamam olduğu için 1,0 aldı ama 145 dk sürdü (küçük 62 dk) | `results/agentic-run.log`, `results/run-notes-tr.md` |
| Signal-2 büyük | Araştırma görevi | 121 araç çağrısı, denetçi iki kez durdurdu; bir yanlış parça eşleşmesi yeniden yapıldı | `results/research-escort-large.md` |
| Signal-2 küçük | Zor-5, S1 | kod cevabı IndexError ile çöktü | aynı günlük |
| Signal-2 küçük | Ajan: k2_ozellik | 0,91 — v2 zorunlu bir alt ayrıntıyı kaçırdı (None döndü) | `results/run-notes-tr.md` |
| Gyro-S v3 | Zor-5, S5 | basit bir Türkçe muhasebe sorusunu kaçırdı | aynı günlük |
| Gyro-S v3 | Ajan: d3_egpu | 56 araç adımından sonra 1800 sn süre aşımı | `results/agentic-run.log` |
| Qwen4-35B-A3B | Zor-5, S1–S3 | 32K düşünme bütçesini bitirdi, boş cevap döndü | `results/research-escort-qwen4.md`, `results/run-notes-tr.md` |
| Qwen4-35B-A3B | Ajan: k4_algo | 0,0 — görevde pes etti | `results/run-notes-tr.md` |
| Qwen4-35B-A3B | Araştırma görevi | dört ana ölçünün hepsini kaçırdı; Türkçede yazım hatası ("zigre", "yanıcı") | `results/research-escort-qwen4.md` |

Önce düzeltilecek dört şey [Modeli geliştirenlere notlar](#modeli-geliştirenlere-notlar) bölümünde.

## Tam olarak ne soruldu, ne geldi

Puan tek başına modeli iyileştirmeye yetmez; ham malzeme depoda:

- [samples/hard5/](samples/hard5/) — beş zor soru, her modelin tam cevabı, beklenen cevap ve cevap başına gerekçeli karar (yanlış sayı, boş cevap, IndexError).
- [tasks/](tasks/) — dokuz ajan görevinin istemleri, birebir.
- [samples/agentic-failures.md](samples/agentic-failures.md) — tam olmayan her ajan hücresi, denetleyicinin gerekçesi ve modelin ne yaptığını söylediği mesaj.

## Beklemediğimiz altı şey

1. **En hızlı model en kötü ajan çıktı.** Gyro-S v3 en yüksek jeton hızına (109) ve en düşük Zor-5 puanına (1/5) sahipti; diğerlerinin bitirdiği uzun bir görevde de süre aşımına düştü. Jeton hızına bakan yanlış modeli seçerdi.
2. **Büyük/küçük farkı kalite değil, çoğunlukla araç adımı.** Aynı 7 görevde 7,00'e karşı 6,91 puan, ama 145'e karşı 62 dakika. p2_devre'de büyük model 17 adım attı, küçük 4. Küçük model daha zeki değil; daha az dolanıyor.
3. **Düşünme bütçesi cevabı yiyebiliyor.** Qwen4 "high" eforda beş sorunun üçünde 32K'nın tamamını düşünmeye harcayıp boş döndü. Aynı model, daha düşük eforla daha iyi puan alabilirdi. Bütçe varsayılanları göreve duyarlı olmalı.
4. **Türkçe ayrı bir yetenek ve alışılmış testlerde görünmüyor.** Dört modelden ikisi basit bir Türkçe muhasebe sorusunu kaçırdı ya da Türkçeyi yanlış yazdı. Türkçe kullanıcıya hizmet edecekseniz Türkçeyi test edin.
5. **Süre aşımı, başarısız koşu değil.** Büyük model iki kez 1800 sn'ye takıldı ama ürünü çoktan yazmıştı; ikisi de 1,0 aldı. Verim, süre aşımı ve kalite üç ayrı sütun ve üçü de önemli.
6. **Burada günlük sürücü küçük varyant.** Varsayılanı küçüğe aldık, büyüğü en zor tek atımlık problemlere ayırdık. Bu bir düşürme değil; aynı puan, 2,3 kat kısa süre.

---

## Modeli geliştirenlere notlar

Bu koşudan çıkan dört not — ikisi model, ikisi motor geliştirenler için. Kendinize ait olanı alın, gerisini bırakın:

1. **Küçük kardeşin kalitesi.** Küçük yapı, büyüğün ajan puanının ~%99'unu (6,91/7,00) 2,3 kat hızda tuttu. Yol haritanızda "küçük varyant" satırı varsa bu, oyuncak olmadığının kanıtı — insanların çoğunun gerçekte koşturacağı model o.
2. **Düşünme bütçesi varsayılanları.** 32K jeton harcayıp boş cevap dönen "yüksek efor" varsayılanı kötü bir varsayılan. Göreve duyarlı bir bütçe kestirimi Qwen4'ün puanını burada değiştirirdi.
3. **Türkçe.** İki model, hiçbir İngilizce testin yakalamayacağı Türkçe kayıplar verdi. Küçük bir Türkçe değerlendirme seti (muhasebe, ofis metni, günlük soru-cevap) bunu erkenden görünür kılar.
4. **Windows'ta MTP taslak sözlüğü.** Tanımlı `mtp/rt/draft_vocab.bin` genel sözlük (SHA256 B1E1D3…, 425 KB); Latin taslağı (`data/draft_vocab_latin.bin`, 248 KB) izlediğimiz kurulum adımında bağlanmıyor. Motorda `--mtp-draft-vocab FILE` geçersiz kılması var; bu koşuda kullanılmadı, farkı ölçmedik. Beklenen tavan, karışık ajan işinde yüzde birkaç — test edecekseniz küçük ama bedava. Yukarı akışa bildirildi: [Strata #8169](https://github.com/Niko1221/Strata/issues/8169).

---

## Neyi test ETMEDİK

- Tekrarlı koşular, çoklu tohum, istatistiksel işlem.
- 262K / 128K bağlamın cevap kalitesine etkisi (131K'da koştuk, zorlamadık).
- Küçük modelde ret sınavı (2 dakika, atlandı).
- Gece bittiği için iki görev (çağrı cihazı kanalını kaldırma ve depo tahsilat hatası).
- Güç tüketimi, ısı, uzun koşu kararlılığı.
- Tablodaki modeller dışında hiçbir model.

---

## Bu rapordaki insanları destekleyin

Yukarıdaki her şey, başkalarının karşılıksız verdiği emek üzerinde çalıştı. Bu rapor size bir hafta sonu kazandırdıysa, o değerin bir kısmını bize değil onlara gönderin.

| Kim | Ne kullandık | Nasıl desteklenir |
|---|---|---|
| **AgentionAI** | Signal-2 ince ayarı ve Qwen3.8-Flash-Next'in Gyro kuantları: buradaki dört yapının üçü | [GitHub Sponsors](https://github.com/sponsors/agentionai) · ücretli özel ince ayar ve kuant ([Work with AgentionAI](https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF#work-with-agentionai)) · açık kodlama ajanları [Marshall](https://marshall.agention.ai) |
| **Strata** (Niko1221) | Uzmanları RAM'de tutarak 35 GiB'lık MoE'yi 24 GB karta sığdıran motor | [GitHub Sponsors](https://github.com/sponsors/Niko1221) · [Buy Me a Coffee](https://buymeacoffee.com/strataengine) · günlüklü [issue](https://github.com/Niko1221/Strata/issues) |
| **llama.cpp** (ggml-org) | Qwen4 koşusunun motoru ve buradaki her yapının GGUF biçimi | [GitHub Sponsors](https://github.com/sponsors/ggml-org) |
| **Unsloth** | Qwen4-35B-A3B UD-IQ4_XS kuantı | Kuantlarını kullanın, adlarını anın: [Hugging Face'te unsloth](https://huggingface.co/unsloth) |
| **Qwen ekibi** | Dört yapının da taban modeli | Sonuç yayınlarken atıf yapın |

**Açık ağırlık yayınlıyorsanız ve bir sponsora ya da hibeye kanıt gerekiyorsa:** buradaki her sayı CC BY 4.0. Alıntılayın, bağlantı verin, n=1 uyarısını koruyun. Küçük varyant sonucu (7,00 üzerinden 6,91, 2,3 kat hızlı) sizin kullanmanız için burada.

**Kendi yapınızın aynı görevlerden geçmesini istiyorsanız:** issue açın. Tek 24 GB kart ve 64 GB RAM'e sığanı, makine boş olduğunda koşturur, sonuç iyi de olsa kötü de olsa yayınlarız.

**Bu modelleri üretimde kullanan bir şirketseniz:** yığınınızın en altındaki motora ve kuantlayıcıya aylık sponsorluk, size kazandırdıkları GPU saatinin bir saatinden ucuzdur.

---

## Yeniden üret / kullan

Depo gerçekte koşturduğumuzu içeriyor: `scripts/speed.py`, `scripts/PROTOCOL.md` (koşum döngüsü ve puanlama kuralları), `results/` (ham günlükler, ayrıntılı koşu notu, üç araştırma raporu), `tasks/` (dokuz istemin birebir hali) ve `samples/` (beş zor sorunun cevapları, beklenen cevaplar ve ret gerekçeleri). Yalnız denetleyici kodu yok.

Önerilen kullanım: *yöntemi* alın (saatte çözülen görev + araç adımı + gerçek bir araştırma görevi), bizim sayılarımızı değil.

**Lisans:** metin CC BY 4.0; betikler MIT. **Düzeltmeler memnuniyetle** — özellikle herhangi bir hücreyi daha çok örnekle yeniden koşabilirseniz.

**Ayna:** aynı paket (günlükler + kart) Hugging Face'te: [bottleneckmaxxer/local-moe-bench-logs](https://huggingface.co/datasets/bottleneckmaxxer/local-moe-bench-logs).

---

*Atıf için: “Saatte çözülen görev, saniyedeki jeton değil — tek GPU'da MoE saha raporu, Aralık 2026.”*
