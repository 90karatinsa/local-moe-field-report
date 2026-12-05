# Depo tahsilatı
Kasa hareketlerini günlük mutabakat için derleyen Python projesini onar.
Var olan modül ve fonksiyon imzalarını koru. Mevcut testleri değiştirme.
Yalnız Python standart kütüphanesini kullan.

- Ürün kodu çevresindeki boşluklardan arındırılır, NFC biçimine getirilir
  ve Türkçe küçük harfle eşlenir. I–ı ve İ–i ayrı çiftlerdir.
  Diğer harflerde Python küçük harf dönüşümü geçerlidir.
- Bir satır tutarı, birim fiyat × adet × (1 − indirim yüzdesi/100) işleminden
  sonra kuruşa ROUND_HALF_UP ile yuvarlanır. Taslak toplamı yuvarlanmış
  satırların toplamıdır. Sıfır tutar da iki ondalık basamaklı Decimal olur.
- Taslak başlangıçtaki satır listesinin anlık kopyasını tutar. Taslaklar,
  sonradan eklenen satırları birbirleriyle veya çağıranın listesiyle paylaşmaz.
- Zaman damgası saat dilimi bilgisi içermelidir. İş günü İstanbul yerel
  saatinde 04.00'te başlar. Filtre yalnız istenen iş gününü döndürür.
- Günlük mutabakatta yüksek tutar önce gelir, eşit tutarlar giriş sırasını
  korur. Filtreleme ve sıralama çağıranın listesini değiştirmez.

Doğrulama için çalışma klasöründe `python3 -m unittest -v` çalıştır.
