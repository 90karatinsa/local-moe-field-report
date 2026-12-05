# Bildirim önizlemesinden çağrı cihazını kaldır
Bildirim önizleme aracında eski çağrı cihazı (pager) desteğini kaldır.
`terminal` ve `webhook` kanallarının API, JSON, CLI ve çıktı davranışını koru.
Bu araç yalnız önizleme üretir.

- `pager` kanalı ayar yükleme ve doğrudan gönderim planında bilinmeyen kanal gibi
  `ValueError` doğurmalı. CLI bu hatayı verirse çıkış kodu 2 ve stderr mesajı
  vermeli. `--pager-prefix` bilinmeyen seçenek olarak reddedilmeli.
- `pager_prefix` ve `pager_width` ayarları bilinmeyen anahtar kuralıyla
  `ValueError` doğurmalı, değerleri boş veya varsayılan da olsa.
- Çağrı cihazına özgü modülü, kodu, sabitleri, içe aktarmaları, argümanları,
  ayarları, örnekleri, testleri ve belge içeriğini kaldır; eski özellik
  adları (`pager`, çağrı cihazı vb.) yorumlarda ve metin sabitlerinde de
  geçmemeli. Genel bilinmeyen kanal ve bilinmeyen ayar yollarını kullan.
- Kalan testleri koru. `terminal` biçimi ve `webhook` JSON şeması, sıralama,
  öncelik filtresi, UTC zaman damgası ve kanal üstüne yazma davranışı sürecek.

`python3 -m unittest discover -v` ile kontrol et. Yalnız standart kütüphane.
