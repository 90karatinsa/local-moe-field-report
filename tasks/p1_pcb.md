# Dört konnektörlü kontrol kartını onar
`kontrol.kicad_pcb` dosyasını metin olarak düzenle. KiCad 10.0.1 ile
`kicad-cli pcb drc --severity-error --exit-code-violations kontrol.kicad_pcb`
komutunun hata ve bağlanmamış öğe sayısı sıfır olmalı.

- Kart iki katmanlıdır. Yalnız F.Cu ve B.Cu izleri ve gerekirse bu iki katman
  arasında normal through via kullan. Bakır bölgeleri ve başka öğe ekleme.
- Dört konnektörün her pad numarası ve pad ağı aynı kalmalı. Pad
  geometrilerini, konnektör katmanlarını ve diğer footprint öğelerini koru.
  Konnektör merkezi başlangıç konumundan en fazla 0,05 mm, dönüşü en fazla
  0,1° değişebilir. Kart kenarını, katmanları ve kart ayarlarını koru.
- `kontrol.kicad_dru` dosyasını koru. Proje ayarı, DRC dışlaması ve
  benzeri bir yöntemle tasarım kurallarını değiştirme.
- Her ağın bütün padleri birbirine bağlı olmalı. Her yeni veya kalan
  bakır, kendi ağında bir pade bağlı olmalı. İz genişliği ve bakır/kenar
  payları kartın kurallarına uymalı.

Teslim dosyası `kontrol.kicad_pcb`. KiCad ölçüleri milimetredir.
