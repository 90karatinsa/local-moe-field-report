# Sipariş defterine kısmi iade
Çalışan sipariş defterine satış tarihi dışında da yapılabilen kısmi iade ekle.
Satış fiyatları tam sayı kuruştur. Mevcut satış, rapor ve CLI davranışını koru.

- `Defter.iade(iade_id, siparis_id, gun, adetler)` ekle. `adetler`, SKU → pozitif
  tam sayı sözlüğüdür. İade kimliği boş veya yalnız boşluk olamaz. Her SKU
  siparişe ait olmalı. İade günü ISO YYYY-MM-DD ve satış gününden önce olamaz.
  Bir SKU'nun birikimli iadesi satılan adedi geçemez. Birden fazla SKU'lu
  başarısız işlem bütün olarak geri çevrilir.
- Aynı iade kimliğiyle aynı sipariş, gün ve adetler tekrar verilirse işlem
  etkisizdir. Sözlük sırası önemsizdir. Kimliği farklı içerikle yeniden
  kullanmak veya geçersiz iade yapmak `ValueError` doğurur.
- `gunluk(defter, gun)` satış anahtarlarını ve anlamlarını korur. Varsayılan
  çıktıya `iade_adet`, `iade_kurus`, `net_kurus` ekler. Satışlar satış
  gününde, iadeler iade gününde sayılır. İade tutarı özgün birim fiyatla
  hesaplanır. Net kuruş o günün cirosu eksi o günün iade tutarıdır.
- `python3 -m kasa --dosya DOSYA iade ID SIPARIS GUN SKU=ADET [SKU=ADET ...]`
  işlemi kalıcı yazar. Tekrarlanan SKU argümanı hatadır. Başarıda çıkış kodu
  0, hata durumunda 2 ve stderr'de mesaj olmalı. Veri dosyası hata durumunda
  bayt bayt aynı kalmalı. Geçerli tekrar da dosyayı yeniden yazmaz.
- `rapor GUN --sadece-satis` yeni iade ve net alanları olmadan eski JSON'u verir.
- `yukle` mevcut sürüm 1 JSON'u iadesiz okur. Her gerçek kayıt (satış veya iade)
  atomik olarak sürüm 2 yazar. Sürüm 2, sürüm 1'deki `siparisler` dizisini korur
  ve `iadeler` dizisi ekler; sürüm 2'de `iadeler` alanı zorunludur (eksikse
  reddedilir). Her iade bir
  `{"id": "...", "siparis_id": "...", "gun": "YYYY-MM-DD", "adetler": {"SKU": 1}}`
  nesnesidir. `yukle` iki sürümü de destekler ve geçersiz/kopya iade kayıtlarını
  reddeder. Okumak veya raporlamak dosyayı göç ettirmez.

Örnek eski biçim `ornek-v1.json` dosyasında. Yalnız standart kütüphaneyi kullan.
