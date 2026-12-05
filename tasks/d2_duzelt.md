# Parametrik kutuyu ve vida bağlantısını tamamla
`kutu.scad` dosyasını düzelt. Bütün ölçüler mm'dir. Üst düzey parametre
adlarını, varsayılan değerleri ve `parca` seçimlerini koru. Model, geçerli
ölçüler değiştirildiğinde de aşağıdaki geometrileri üretmeli.

- `parca="govde"` gövdeyi (0,0,0) orijininde üretir. Dış sınırlar
  X=0..en, Y=0..boy, Z=0..yukseklik'tir. Açık üstlü dikdörtgen kutunun
  dört duvarı `et`, tabanı `taban` kalınlığındadır.
- `parca="kapak"` kapağı yerel koordinatlarında üretir. Düz kapak plakası
  gövdeyle aynı XY sınırlarında ve Z=0..kapak_et aralığındadır.
  Altındaki dikdörtgen bilezik Z=-gecme..0 aralığındadır. Bilezik
  gövdenin iç boşluğuna ortalanır ve dört tarafta ayrı ayrı `bosluk`
  kadar yatay açıklık bırakır. Bileziğin her duvarı 2 mm kalınlığındadır.
- Dört bağlantı ekseni (s,s), (en−s,s), (s,boy−s), (en−s,boy−s)
  noktalarındadır. s = et + 7 mm.
- Gövdede, her eksende tabana birleşik 8 mm çaplı silindirik vida
  yükseltisi oluştur. Yükseltinin tepesi z=yukseklik−2'dir. Tepeden
  aşağı 6 mm derinlikte 2,5 mm çaplı kör pilot delik aç.
- Kapakta aynı eksenlere 3,2 mm çaplı geçme delikleri aç. Her deliğe
  üst yüzden başlayan 90° havşa ekle. Üst yüzeyde çap 6,2 mm'dir.
- `parca="montaj"` gövdeyi ve kapağı birlikte gösterir. Kapağın yerel
  orijini montajda (0,0,yukseklik)'tedir.

Her parça tek bağlı, kapalı ve manifold katı olmalı. Dış sınır kutusu
toleransı ±0,05 mm, dairesel çap sapması en çok 0,05 mm'dir. Sınanan ölçü
aralıkları en=50..110, boy=46..90, yukseklik=16..40, et=2..4,
taban=2..4, kapak_et=2..4, gecme=3..7, bosluk=0,25..0,65'tir.

`openscad -D 'parca="kapak"' -o kapak.stl kutu.scad` ile dışa aktarımı
dene. Teslim dosyası `kutu.scad`.
