# Bakım koridorunda anlık rezervasyonlar
`koridor.py` içindeki `calistir(islemler)` fonksiyonunu tamamla.
Girdi, bir kez okunabilen sonlu bir işlem dizisidir. İşlemler tuple veya list
olabilir. Her aralık [sol, sağ) biçimindedir. Sol ve sağ tam sayı, büyüklükleri
en çok 10¹² ve sol < sağ olmalıdır. bool tam sayı kabul edilmez.

- `("ekle", kimlik, sol, sag)` aralığa bir rezervasyon ekler. Kimlik boş
  olmayan str'dir. Etkin olan kimlik tekrar eklenemez.
- `("sil", kimlik)` etkin rezervasyonu kaldırır. Kimlik yeniden kullanılabilir.
  Eksik kimliği silmek hatadır.
- `("olc", sol, sag)` bir tuple üretir. Sırasıyla bu aralıkta rezervasyonsuz
  birim sayısı, aynı anda etkin en çok rezervasyon sayısı ve bu en yüksek
  doluluğun ilk görüldüğü tam sayı koordinat gelir. Tamamen boş aralıkta
  sonuç `(sag - sol, 0, sol)` olur.
- `("bos", sol, sag, k)` aralıkta artan sıradaki k'ncı rezervasyonsuz
  tam sayı koordinatı üretir. k pozitif tam sayıdır, 1 ilk birimdir.
  Yeterince boş birim yoksa sonuç None'dır.

Yalnız sorguların sonuçlarından oluşan bir listeyi işlem sırasıyla döndür.
Geçersiz işlemde `ValueError("işlem N")` yükselt. N ilk geçersiz işlemin
sıfır tabanlı indisidir. Girdiyi değiştirme ve çağrılar arasında durum taşıma.

En fazla 200.000 işlem vardır. Gizli başarım sınaması 150.000 işlemi 8 saniyede
bitirmeyi gerektirir. Standart kütüphaneyi kullan. Görünür testleri koru.
