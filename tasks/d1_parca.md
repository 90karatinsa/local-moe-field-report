# Kaburgalı duvar braketi
OpenSCAD ile `parca.scad` dosyasında bir imalat modeli oluştur. Bütün ölçüler
mm'dir. Orijin tabanın sol, duvar tarafındaki alt köşesidir. X en,
Y duvardan ileri uzaklık, Z yüksekliktir. Tek bir birleşik katı üret.

- Tabanın z aralığı [0, 6], dış ölçüsü 64×46'dır. XY planındaki dört
  köşenin her birini, iki komşu kenar üzerinden 3 mm alarak 45° kes.
- Duvar x=0..64, y=0..6, z=6..48 aralığındadır. XZ görünümünde yalnız
  iki üst köşeyi, iki komşu kenar üzerinden 4 mm alarak 45° kes.
- İki takviye kaburgasının x aralıkları [10,14] ve [50,54]'tür.
  Her birinin YZ kesiti üçgendir. (y,z) köşeleri (6,6), (38,6), (6,36).
- Tabanda Z yönünde iki geçme deliği vardır. Merkezler (x,y) = (22,34)
  ve (42,34), çapları 5'tir.
- Tabanda bir oblong geçme açıklığı vardır. (27,18) ile (37,18) arasındaki
  doğru parçasından XY düzleminde en fazla 2 mm uzaklıkta kalan alanı
  tabanın tam kalınlığından çıkar.
- Duvarda Y yönünde iki havşa vardır. (x,z) merkezleri (21,30) ve (43,30).
  Delik çapı 4,5'tir. Her deliğin 90° konik havşası y=0 dış yüzünde
  9,5 mm çapla başlar ve y=2,5'te geçme deliği çapına ulaşır.
- Kesitler ve delikler belirtilen yönlerde doğrusaldır. Eğri
  yüzeylerde çap sapması en çok 0,05 mm olsun.

`openscad -o parca.stl parca.scad` ile dene. STL kapalı, manifold ve tek
bağlı katı olmalı. Dış sınır kutusu 64×46×48'dir, hacim toleransı ±%2'dir.
Teslimde dışa aktarılabilir `parca.scad` dosyası gerekir.
