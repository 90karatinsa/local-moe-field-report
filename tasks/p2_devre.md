# USB-C beslemeli 3,3 V saat üreteci
`devre.json` dosyasında netlist oluştur. Bu dosya nesnesi `bilesenler` ve
`aglar` dizilerini içerir. Ağ kaydı `{"ad":"VCC","uclar":["U1.OUT","U2.VCC"]}`
biçimindedir. Ağ adlarını sen seç. Her uç tam bir ağda bulunmalı.

Bileşen kaydı `{"id":"R1","tur":"R","deger":5100}` biçimindedir.
R ohm, C farad cinsinden JSON sayısıdır. Diğer türlerde `deger` yoktur.
Yalnız aşağıdaki bileşenleri ve uçları kullan.

| Kimlik | Tür | Uçlar |
|---|---|---|
| J1 | USB_C | A4, A9, B4, B9, A1, A12, B1, B12, CC1, CC2 |
| U1 | LDO_3V3 | IN, OUT, EN, GND |
| U2 | CMOS555 | GND, TRIG, OUT, RESET, CTRL, THRES, DISCH, VCC |
| D1 | LED | A, K |
| R1–R5 | R | 1, 2 |
| C1–C5 | C | 1, 2 |
| J2 | TEST | OUT, GND |

- J1'in VBUS uçları A4, A9, B4, B9'dur. Bunları U1.IN ve U1.EN'e bağla.
  A1, A12, B1, B12 topraktır. CC1 ve CC2'yi ayrı ayrı 5,1 kΩ ile toprağa
  çek. CC1 için R1, CC2 için R2 kullan.
- U1.OUT, 3,3 V hattını oluşturur. U1.GND, U2.GND ve J2.GND topraktır.
  C1, U1 girişinde 1 µF ve C2, U1 çıkışında 1 µF olmalı.
  U2.VCC ve U2.RESET 3,3 V'a bağlanmalı. C3, 3,3 V ile toprak arasında
  100 nF ve C4, U2.CTRL ile toprak arasında 10 nF olmalı.
- R3 ile D1 seri güç göstergesidir. 3,3 V → R3 → D1.A, D1.K → toprak.
  Nominal LED ileri gerilimi 2,00 V ve hedef akım 2,0 mA ±%10'dur.
- 555 astable için R4, 3,3 V ile U2.DISCH arasında, R5 ise U2.DISCH ile
  ortak U2.TRIG/U2.THRES düğümü arasındadır. C5 bu ortak düğümden toprağa
  bağlanır. U2.OUT yalnız J2.OUT'a bağlanır.
- Hedef 1 kHz ±%5 ve yüksek görev oranı %60 ±3 yüzde puandır.
  Hesapta f = 1 / (ln(2) × (R4 + 2×R5) × C5), görev oranı =
  (R4 + R5) / (R4 + 2×R5). Nominal değerleri kullan.
- R1–R5 E24 serisinden 100 Ω–1 MΩ aralığında olmalı. C5 E12 serisinden
  10–100 nF aralığında olmalı. Direnç ve kapasitör uçları yer değiştirebilir.

Model yalnız nominal elektriksel doğruluğu değerlendirir. Çıktı yalnız
`devre.json` dosyasıdır. Biçim örneği başlangıç dosyasında bulunur.
