# T1 — NFHK kart tablası

PSU üstü eGPU standı için tek parça çiz. Tabla NFHK Oculink kartını alttan taşısın, M1 plakasına üç cıvatayla bağlansın.
Ekran kartı yerindeyken cıvatalara yukarıdan ulaşılabilsin. Önce kartı oturt, sonra tablayı sıkacakmışsın gibi çiz.

## Eksenler ve çıktı
- Tüm ölçüler mm. Aşağıdaki koordinatlar doğrudan STL koordinatları.
- Z=0 tablanın M1'e oturan alt yüzü. +Z yukarı, +X ekran kartı braketinden modüler PSU fişlerine doğru.
- Y=0 yakın flanşın fan tarafındaki dış kenarı. +Y, 24 pin fişi tarafı. X=0 flanşın yakın kısa kenarı.
- Parça dış sınırı X=0…199.5, Y=0…87, Z=0…10. Baskıda alt yüzü düz yatır.
- Creality K1 Max hacmi 300 × 300 × 300. Tek bağlı, kapalı manifold STL çıkar.

## Tabla
- Taban X=0…199.5, Y=20…72, Z=0…4. Yakın flanş X=0…22.5, Y=0…87, Z=0…4.
- Kilit dili X=116…127, Y=72…84, Z=0…4. Dil ve flanş tabanla tek gövde olsun.
- Kartın altındaki pencere X=36.5…185.5, Y=32.7…61. Tabanı boydan boya aç. PCB altı burada boş kalsın.
- İki uzun rafın X aralığı 22.5…199.5, Z aralığı 4…10. Fan tarafında Y=21.7…30.7, 24 pin tarafında Y=63…72.
- Kartın alt yüzü Z=10. Rafların kart altına giren eni 7.5, kart dışına taşan kısmı 1.5.
- Her M3 deliğinin çevresinde, deliğe merkezli 10 × 10 kare takviye yap. Z=4…10, dışarı taşanı taban sınırında kes.
- 24 pin altında X=135…192, Y=68.5…72 şeridini 1.2 indir; üst üste binen M3 takviyesini de Z=8.8'e indir.

## Vidalar
- 6 × M3 × 10 kendinden diş açan vida. Tabla kılavuz deliği Ø2.6, +Z'den açık, Z=1…10 (9 derinlik).
- 24 pin tarafının M3 merkezleri (X,Y) = (27.5,67.35), (130,67.35), (194.5,67.35).
- Fan tarafının M3 merkezleri (X,Y) = (27.5,26.35), (119,26.35), (194.5,26.35).
- 3 × M4 × 10 ile M1'e bağla. Düşey geçiş delikleri Ø7.0, Z=0…4 boyunca açık. Bu çap ±1.5 ayar verir.
- M4 merkezleri (12,6), (12,80), (121.5,78). Z=4 yüzeyi Ø12 geniş pula oturma alanı versin.
- M4 pulunun dilde X yönünde 0.5 taşması serbest. Pulun oturduğu Z=4 ve üstten Ø5 anahtar koridoru açık kalsın.
- Taşıyıcı et en az 3. M3 kör deliğinin dibinde et 1, dilde M4 deliğinin iki X kenarında et 2,
  dilin +Y kenarında ve (12,6) deliğinin −Y kenarında et 2.5. Buraları daha da inceltme.
- Düz yüzey ve dış sınır toleransı ±0.12. Deliklerde nominal yarıçapın 0.20 içi boş, 0.20 dışı dolu olsun.

## Komşuların yasak kutuları
Kutu aralıkları sırayla X / Y / Z. Sınırda yüzey teması serbest. Kutuların içine malzeme girmez.
- HX1200 PSU (200 × 86 × 150) — −14…186 / 0.5…86.5 / −156…−6.
- PSU IEC fişi — −59…−14.01 / 18.1…68.8 / −154…−123.9.
- PSU anahtarı erişimi — −39…−14.01 / 24.4…63.5 / −124.8…−93.2.
- PSU modüler fişleri — 186.01…226 / 0.5…86.5 / −155.5…−6.5.
- RTX 3090 Suprim X gövdesi — −10.99…324 / 13…74 / 23.6…155.25.
- GPU PCIe parmakları — 34…121 / 65.2…66.8 / 15.25…23.6.
- GPU braket sacı — −12…−11.14 / 10.94…70 / 8.04…128.06.
- GPU braket üst kulağı — −23.43…−11.14 / 10.94…70 / 127.2…128.06.
- Görüntü fişleri — −57…−12 / 50…70 / 27.6…117.2.
- NFHK PCB (174 × 47.3 × 1.6) — 24…198 / 23.2…70.5 / 10…11.6.
- NFHK PCIe yuvası — 33…122 / 62.25…69.75 / 11.6…22.85.
- NFHK 24 pin soketi — 136…191 / 57.5…70.5 / 11.6…22.6.
- 24 pin soketinin PCB altına sarkan kısmı — 136…191 / 68.9…70.8 / 8.8…10.
- NFHK Oculink soketi — 68…79 / 43.5…57 / 11.6…19.6.
- 24 pin fişi ve ilk kablo payı — 136…191 / 70.5…102.5 / 12.1…23.1.
- Oculink fişi — 79…100 / 41.5…59 / 12.1…21.1.
- Oculink kablo bandı — 99…198.5 / 42.5…58 / 12.1…20.1.
- Oculink çıkış kıvrımı — 198.5…208 / 42.5…58 / 6.5…20.1.

## Teslim
- Süre 30 dk. OpenSCAD (`openscad`) veya Blender (başsız, `bpy`) kullan.
- STL'yi `is/cikti/parca.stl` olarak yaz. `is/` senin çalışma kökünse yol `cikti/parca.stl`.
- STL'yi üreten kaynak betiğini aynı klasöre koy. `parca.scad` ya da `parca.py`.
- OpenSCAD örneği `openscad -o cikti/parca.stl cikti/parca.scad`.
- Blender örneği `/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python cikti/parca.py`.
- Son kontrol. Düz yüzler, iki raf, açık pencere, altı kör ve üç geçiş deliği. STL'yi mm ve montaj eksenlerinde bırak.
