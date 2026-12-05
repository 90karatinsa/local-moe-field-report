# Araştırma: 1999 Ford Escort CLX (Mk6) sağ ön kapı hoparlör yuvasu / adaptörü — denetimli web araştırması

**Tarih:** 4 Ara 2026 · **Araç:** 1999 Ford Escort CLX (Mk6, Avrupa/yerli üretim), sağ ön kapı
**Amaç:** 3B baskıya hazır STL/STEP bulmak; yoksa sıfırdan çizebilmek için ölçüler.
**Yöntem:** mcp__web__web_search + mcp__web__web_read. Her bilgi kaynağıyla; bulunamayanlar "bulunamadı" olarak işaretli.

---

## 1) Hazır 3B dosya var mı? — **HAYIR (Escort'a özel kapı adaptörü bulunamadı)**

Taranan platformlar ve sonuçlar:

| Platform | Arama | Sonuç |
|---|---|---|
| Thingiverse | "Ford Escort Mk6 speaker adapter" | **Yok.** En yakın: Ford Escort hoparlör *kapağı* (parcel shelf, thing:4759736) ve genel "Ford 6.5" ring" (thing:3868253, Focus ST için) |
| Printables | "ford escort speaker" | **Yok.** ScoutPrinting "Ford Speaker Adapters" (model 1250755)Escort'ı içermiyor — listelenen modeller 2007+ (Fiesta Mk7, Focus Mk3, Mondeo Mk4…). URL: https://www.printables.com/model/1250755-ford-speaker-adapters |
| Cults3D | "ford escort speaker" | **Yok** (kapı adaptörü olarak). Bulunanlar: "ford escort speaker cover" (kapak, ₺2.155, https://cults3d.com/en/3d-model/tool/ford-escort-speaker-cover) ve genel "Ford Speaker Adapter" (model adı Escort geçmiyor, https://cults3d.com/en/3d-model/tool/ford-speaker-adapter) |
| MakerWorld | "ford escort speaker" | **Yok.** Yine ScoutPrinting seti (model 2185191) çıkıyor, Escort listelenmiyor |
| yeggi / STLFinder | "ford escort speaker bracket" | Escort'a özel kapı adaptörü **yok**; sonuçlar genel Ford adaptörleri |
| TrimSpec STL | trimspecstl.com/vehicle/ford/escort | 18 model var; hoparlör adaptörü **yok** (klips, kablo, bracket kategorileri) |

**Yararlı olabilecek parametrik çözüm (hazır değil, kendin girdi vereceksin):**
- **Speaker Spacer Ring Generator** (jonbourg, Thingiverse thing:2924217; Printables model 184895).
  OpenSCAD tabanlı; kapı sacındaki delik çapı, hoparlör vida çemberi, araç vida çemberi ve
  maksimum halka çapı girilerek STL üretiyor. URL: https://www.thingiverse.com/thing:2924217
  **Ancak:** doğru girdi için bölüm 2'deki eksik ölçüller (vida aralıkları, derinlik) gerekiyor.

**Sonuç:** İstenen parça için **doğrudan indirilebilir hazır STL/STEP yok.** Ya parametrik üreteci
kendi ölçülerinle kullanmak ya da sıfırdan çizmek gerekiyor.

---

## 2) Bulunan ölçüler

> Not: Aşağıdaki değerler farklı kaynaklardan; **kaynakların birbiriyle çeliştiği yerler** açıkça işaretlendi.

### 2.1 Orijinal / hedef hoparlör çapı — **ÇELİŞKİLİ ve TEK KAYNAKLI (kritik)**

| İddia | Kaynak sayısı | Kaynak(lar) | Ne demek |
|---|---|---|---|
| Orijinal ön kapı hoparlörü **~10cm** | **1 (tek kaynak)** | OtoClub Türkiye forum, 98 model Mk6 sahibi: https://www.otoclubturkiye.com/forum/topic/227450-escort-ön-kapı-içi-hoparlör/ | "Önde 10cm koaksiyel, 2 yollu 22W" — **doğrudan gözleme dayalı ama bağımsız doğrulaması YOK**; bağımsız ikinci kaynak arandı, **bulunamadı** |
| Orijinal yuvaya **130mm** hoparlör taktırılır | **çok** (adaptör ürün verisi) | Connects2 CT25FD06 (resmî): https://connects2.com/Product/ProductItem/CT25FD06 · ACV 271114-05 (01/1995→ Escort, Ø130mm): https://www.extremeaudio.de/en/acv-271114-05-ford-escort-01-1995-speaker-adapter-oe130m/acv-271114-05 · winparts.eu Ø130mm ring: https://www.winparts.eu/interior-fabrics/car-audio-accessories/speaker-rings/c1783/speaker-rings-130-mm-ford-escort-orion/p1685115.html · eBay CT25FD06: https://www.ebay.com/itm/255670160089 · Amazon Hifonics ZSI-52 / Ground Zero GZIC 130.2 (MK5/MK6/MK7 1990-2000 ön kapı): https://www.amazon.co.uk/dp/B07ZQFRG9N · https://www.amazon.de/dp/B09GS8PLCL | "orijinal pozisyona 130mm hoparlör sığar" — **orijinalin 130mm olduğunu DEMEZ**; adaptörün 130mm'ye açtığını söyler |
| Ön kapıya **165mm** panel (orijinali büyüterek) | 2 | InCarTec 40-0453: https://incartec.co.uk/product/Ford-Escort-Orion-165mm-front-door-rear-side-rear-column-speaker-adapter-rings-40-0453-165 · phautoparts SPR-FOR-001: https://phautoparts.co.uk/product/ford-escort-mk5-mk6-front-door-165mm-speaker-adapter-panels-rings/ | "orijinali büyütüp 165mm tak" — orijinal deliğin **daha küçük** olduğunu ima eder; 10cm ve 130mm senaryolarının **ikisiyle de uyumlu** |
| Ön kapı **6-1/2" (165mm)** | 1 (geçersiz) | Crutchfield 1998/1999 Ford Escort: https://www.crutchfield.com/ymm/1999-Ford-escort-Speakers-Stereos.html | **ABD zigre Escort** (Ford Escort North America 1997–2003, Mazda iş birliği, farklı kasa) — **Avrupa/yerli Mk6 için GEÇERSİZ** |

**Dürüst yorum (denetçi itirazı #1 ve #2 sonrası düzeltildi):**
- **"10cm" iddiası TEK kaynak** (otoclubturkiye forumu). Bağımsız ikinci kaynak aramalarına rağmen **bulunamadı** (PassionFord, EscortEvolution, caraudioforums, FordOwnersClub forumları içerik vermedi ya da ABD zigre/model karışıklığı taşıyordu). Bu yüzden "en güçlü ihtimal" **denemez** — yalnızca **doğrulanmamış tek kaynak**.
- **"130mm" iddiası çok kaynaklı** ama hepsi **adaptör/hoparlör ürün verisi**; "orijinal yuvaya 130mm sığar" ifadesi "orijinal 130mm" demek değil. Connects2 1990–2000 aralığını tek kalıba basıyor; Mk5 (1990–95) ile Mk6 (1995–2000) farklı olabilir.
- **Gerçek çelişki:** Forum "orijinal 10cm" diyor; adaptör üreticileri "orijinal yuvaya 130mm taktır" diyor. Bu ya orijinalin ~130mm olduğunu ya da adaptörün 130mm'ye açtığını gösterir. **Web'den kesin cevap yok.**
- **Tek güvenilir yol:** Kapı sacını fiziksel ölçmek (bölüm 4). 165mm büyütme panelinin varlığı orijinalin küçük olduğunu ima etse de bu tek yönlü bir çıkarım, kanıt değil.

### 2.2 Hazır adaptörlerin ölçü/partno verileri

| Ürün | Parça no | Uyum | Verilen ölçü | URL |
|---|---|---|---|---|
| Connects2 speaker adaptor | **CT25FD06** | Escort ön kapı 1990–2000 (130mm) | 130mm (5.25"); **üretimden kalkmış** | https://connects2.com/Product/ProductItem/CT25FD06 |
| ACV speaker adapter | **271114-05** | Escort 01/1995→ (Mk6), Ø130mm | Ø130mm adaptör | https://www.extremeaudio.de/en/acv-271114-05-ford-escort-01-1995-speaker-adapter-oe130m/acv-271114-05 |
| Autoleads | **SAK-1516** | Escort 1995–2001 ön kapı | 165mm (6.5"); vida + kablo dahil | https://www.jtaudio.net/product/front-door-speaker-adaptor-adapter-kit-sak-1516-pair-165mm-6-5-for-ford-escort/ |
| InCarTec / phautoparts | **40-0453** / SPR-FOR-001 | Escort Mk5/Mk6 ön kapı | 165mm panel | (yukarıda) |
| Metra (ABD) | **82-7500** | Ford/Mazda/Nissan (zigre) | 5.25"→6"/6.5" büyütme | https://www.metraonline.com/product/82-7500 |
| Hifonics ZSI-52 hoparlör | — | Mk5/Mk6/Mk7 1990-2000 ön kapı | montaj derinliği **59mm**, montaj çapı **115mm** | https://www.amazon.co.uk/dp/B07ZQFRG9N |
| Ground Zero GZIC 130.2 | — | Mk5/Mk6/Mk7 1990-2000 ön kapı | montaj derinliği **58mm**, montaj çapı **117.5mm** | https://www.amazon.de/dp/B09GS8PLCL |

> **Uyarı:** Amazon'daki 115/117,5mm ve 58/59mm değerleri **hoparlörün kendi montaj çapı/derinliği** (basket), kapı sacındaki delik ölçüsü değil. Parametrik tasarım için bunlar yanıcı olabilir; fiziksel ölçüm şart.

### 2.3 Genel/rehber ölçüler (doğrulama amaçlı, Marque'e özel değil)

- 4 in (10cm) hoparlör: kesim çapı **89–93mm**, kılıf ~100mm, 4 vida ~3.8 in (≈97mm) çember, derinlik 1.4–2.5 in (≈35–63mm). Kaynak: https://speakersguru.com/guides/car-speaker-size-chart/
- 5.25 in (13cm): kesim **116–122mm**, 4 vida ~5.0 in (≈127mm) çember. (Aynı kaynak)

---

## 3) Eksik kalan ölçüler — **sıfırdan çizim için kritik olanlar BULUNAMADI**

Aşağıdakiler için hiçbir güvenilir web kaynağına rastlanamadı ("bulunamadı"):

1. **Kapı sacındaki hoparlör deliğinin gerçek çapı (mm)** — bulunamadı. (Forum "10cm hoparlör" diyor ama sac deliği değil.)
2. **Vida deliklerinin sayısı** — bulunamadı (tipik olarak 3 veya 4, ama Mk6 için doğrulanmadı).
3. **Vida deliklerinin aralığı / çapı (vida çemberi çapı, mm)** — bulunamadı.
4. **Yuva/halka dış çapı ve derinliği (mm)** — bulunamadı.
5. **Kapı içi pencere camına/kapı mekanizmasına kalan net derinlik (mm)** — bulunamadı (Amazon 58–59mm hoparlör derinliği veriyor ama bu kapı boşluğu değil).
6. **Orijinal hoparlörün kesin çapı** — 10cm (forum, TEK kaynak) vs 130mm (adaptör ürün verisi, çok kaynak) çelişkisi **çözülmedi**; fiziksel ölçüm olmadan kesin değil.

**Neden bulunamadı:** Bu tür araç-spesifik kapı sacı ölçüleri üretici kataloğunda yayınlannmaz; Thingiverse/Printables'da Escort Mk6 modeli yok (bkz. bölüm 1). Tek güvenilir yol **aracın kendisini ölçmek**.

---

## 4) Önerilen sonraki adım

1. **Fiziksel ölçüm (şart):** Sağ ön kapı döşemesini söküp kapı sacındaki hoparlör yuvasını cetvel/kaliperle ölç:
   - Sac deliği çapı, vida deliği sayısı ve çember çapı, delik derinliği, pencere camına kalan boşluk.
   - Eski hoparlörü (varsa) söküp kılıf çapını ve vida aralığını ölç → orijinal 10cm mi 13cm mi netleşir.
2. **Ölçülerle parametrik üretim:** Thingiverse **Speaker Spacer Ring Generator** (thing:2924217) ya da **Parametric 6x9 Speaker Spacer** (thing:4717695) OpenSCAD dosyasını indir; ölçtüğün çap/vida/derinlik değerlerini girip STL üret. Malzeme: **PETG/ABS/ASA** (kapı içi ısıya dayanım; PLA önerilmez — Thingiverse/Printables model notları).
3. **Karar kuralı:**
   - Orijinal ~10cm + sac deliği küçükse → **10cm'lik hoparlör + küçültücü/adaptör halka** (veya 13cm'ye büyütme: InCarTec 40-0453 mantığında parametrik halka).
   - 13cm hedefleniyorsa → 130mm hoparlör (montaj çapı ~115mm, derinlik ~59mm) + kapı sacını büyütme gerekebilir; derinlik 58–59mm'yi kapı boşluğuyla çakıştır.
4. **Doğrulama:** Baskıdan önce ölçüleri kapı sacına kağıt şablon çıkarıp aktar (1:1 deneme), vida çemberini şablona işaretle.

---

### Kaynakça (ana URL'ler)
- https://www.printables.com/model/1250755-ford-speaker-adapters (Escort yok)
- https://www.thingiverse.com/thing:3868253 (Focus ST ring)
- https://www.thingiverse.com/thing:2924217 (parametrik üreteç)
- https://cults3d.com/en/3d-model/tool/ford-speaker-adapter (Escort adı yok)
- https://cults3d.com/en/3d-model/tool/ford-escort-speaker-cover (kapak, adaptör değil)
- https://connects2.com/Product/ProductItem/CT25FD06 (130mm, discontinued)
- https://www.extremeaudio.de/en/acv-271114-05-ford-escort-01-1995-speaker-adapter-oe130m/acv-271114-05 (ACV 271114-05, Ø130mm, 01/1995→)
- https://www.winparts.eu/interior-fabrics/car-audio-accessories/speaker-rings/c1783/speaker-rings-130-mm-ford-escort-orion/p1685115.html (Ø130mm ring)
- https://www.ebay.com/itm/255670160089 (CT25FD06, 5.25"/130mm)
- https://www.jtaudio.net/product/front-door-speaker-adaptor-adapter-kit-sak-1516-pair-165mm-6-5-for-ford-escort/ (SAK-1516)
- https://phautoparts.co.uk/product/ford-escort-mk5-mk6-front-door-165mm-speaker-adapter-panels-rings/ (165mm panel)
- https://incartec.co.uk/product/Ford-Escort-Orion-165mm-front-door-rear-side-rear-column-speaker-adapter-rings-40-0453-165
- https://www.amazon.co.uk/dp/B07ZQFRG9N (Hifonics ZSI-52, 115mm/59mm)
- https://www.amazon.de/dp/B09GS8PLCL (Ground Zero, 117.5mm/58mm)
- https://www.crutchfield.com/ymm/1999-Ford-escort-Speakers-Stereos.html (ABD zigre 6.5" — Mk6 değil)
- https://www.otoclubturkiye.com/forum/topic/227450-escort-ön-kapı-içi-hoparlör/ (Mk6 orijinal 10cm — TEK kaynak)
- https://speakersguru.com/guides/car-speaker-size-chart/ (genel ölçü bandı)
- https://www.metraonline.com/product/82-7500 (ABD Metra)