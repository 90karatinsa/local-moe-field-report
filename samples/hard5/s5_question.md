# Sarnıç Lojistik’in kapanış kaydı

Sarnıç Lojistik, Mavi Hat’ın bankada bloke edilecek tutarını hesaplıyor. Aşağıda kapanış notları, dosya kayıtları ve bankadan gelen dökümler var. Bütün tarihler aynı yılın haziran ayına ait.

1. Kapanış yerel saatle 21 Haziran 00.00’da yapılır. Dosya ve banka kayıtlarındaki saatler UTC’dir. Yerel saat her zaman UTC+3’tür. Kesim anındaki veya daha sonraki kayıtlar bu kapanışa girmez.
2. Hesabın hangi hatta bağlı olduğunu dosyanın kabul anındaki yerel saate göre belirleyin. 18 Haziran 12.00’den başlayarak eski M7 kodu, N2’nin diğer adıdır. Öncesinde M7 ayrı bir hesaptır ve Mavi Hat’a bağlı değildir.
3. N2, yerel 19 Haziran 00.00’a kadar Mavi Hat’tadır. O andan itibaren başka bir hatta bağlıdır. R4, yerel 20 Haziran 00.00’dan başlayarak Mavi Hat’a geçer. S9 her zaman Mavi Hat’tadır.
4. Dosyalar açıldıklarında etkindir. Kesim öncesi hesap düzeltmesi, yazılı hesabı ilk kabul anından itibaren değiştirir. Kesim öncesindeki son iptal veya yeniden açma kaydı dosyanın etkinliğini belirler. Blokeye yalnız etkin Mavi Hat dosyalarını katın.
5. A14 numaralı dosyanın yazılı hesabı M7, kabul zamanı 18 Haz 20.40, rota kodu R2.
6. B20 numaralı dosyanın yazılı hesabı N2, kabul zamanı 18 Haz 21.05, rota kodu R9.
7. C08 numaralı dosyanın yazılı hesabı R4, kabul zamanı 19 Haz 21.00, rota kodu R7.
8. D11 numaralı dosyanın yazılı hesabı R4, kabul zamanı 19 Haz 20.59, rota kodu R2.
9. E73 numaralı dosyanın yazılı hesabı M7, kabul zamanı 20 Haz 18.00, rota kodu R9.
10. F26 numaralı dosyanın yazılı hesabı S9, kabul zamanı 20 Haz 19.15, rota kodu R2.
11. Dosya defterindeki karar kayıtları → F26, 20 Haz 20.58, iptal · E73, 20 Haz 20.10, hesabı S9 olarak düzelt · B20, 20 Haz 21.03, hesabı S9 olarak düzelt · F26, 20 Haz 21.00, yeniden aç.
12. Banka posta kutusu eşlemesi → L4 → A14, U3 → B20, N6 → C08, P8 → D11, K2 → E73, V5 → F26.
13. Banka satırları referans / posta kutusu / işlem zamanı / sisteme giriş zamanı / tutar sırasındadır. Aynı referansın kesimden önce sisteme giren en son sürümü geçerlidir. Bu sürüm hükümsüzse o referansın tamamını atın. Eksi tutar iadedir.
14. İlk banka dökümü şu satırları içeriyor. `T11 / L4 / 18 Haz 20.47 / 18 Haz 20.52 / 462,49 EUR` · `T21 / N6 / 19 Haz 21.10 / 20 Haz 10.00 / 475,45 USD` · `T22 / N6 / 20 Haz 12.00 / 20 Haz 12.05 / -54,22 USD` · `T41 / V5 / 20 Haz 19.25 / 20 Haz 19.50 / 283,94 EUR` · `T42 / U3 / 19 Haz 11.10 / 19 Haz 11.20 / 776,18 USD`.
15. İkinci dökümde `T31 / K2 / 20 Haz 00.16 / 20 Haz 00.30 / 12621,91 TL` · `T12 / L4 / 18 Haz 20.53 / 19 Haz 08.14 / -53,00 EUR` · `T43 / P8 / 19 Haz 21.05 / 19 Haz 21.50 / 583,81 USD` satırları var.
16. Düzeltme dökümü şu satırları içeriyor. `T22 / N6 / 20 Haz 12.00 / 20 Haz 20.56 / hükümsüz` · `T11 / L4 / 18 Haz 21.02 / 20 Haz 18.00 / 475,10 EUR` · `T11 / L4 / 18 Haz 21.02 / 20 Haz 21.00 / 654,15 EUR`.
17. Son dökümde `T23 / N6 / 20 Haz 20.51 / 20 Haz 20.55 / -45,44 USD` · `T33 / K2 / 20 Haz 20.34 / 20 Haz 21.00 / 2091,47 TL` · `T13 / L4 / 20 Haz 13.46 / 20 Haz 16.23 / -6,48 EUR` · `T32 / K2 / 20 Haz 20.00 / 20 Haz 20.59 / -1143,65 TL` satırları var.
18. Bir birim yabancı paranın TL karşılığı 18 Haziran’da EUR için 36,7350, USD için 33,8470. 19 Haziran’da yalnız EUR kuru ilan edilmiş ve değeri 36,9825. 20 Haziran’da yalnız USD kuru ilan edilmiş ve değeri 34,4175. Kur tablosunun tarihleri yereldir.
19. Her hareketi işlem zamanının yerel günündeki kurla çevirin. O para birimi için o gün ilan yoksa daha önceki en son ilanı kullanın. TL hareketleri aynen alın.
20. Çevrilen her kalemin mutlak değerini ayrı ayrı en yakın kuruşa yuvarlayın. Yarım kuruşta bir üst kuruşu seçin, sonra işareti geri koyun. Her dosyada hareketleri toplayın ve neti eksi çıkarsa sıfır alın.
21. R2 ve R7 kırılgan, R9 standart rotadır. Her sınıf için dosya netlerini bir araya getirin. Kırılgan sınıf toplamının ilk 25.000 TL’sinin %7’si, varsa aşan tutarın %11’i bloke edilir. Standart sınıfta net toplamın %4’ü bloke edilir.
22. Her sınıfın bloke tutarını ayrı ayrı, yarım kuruş yukarı kuralıyla en yakın kuruşa yuvarlayıp bu iki tutarı toplayın.

Mavi Hat için toplam kaç kuruş bloke edilecek? Hangi dosyaların ve banka hareketlerinin dahil olduğunu ve ara toplamlarını kısaca göster. Son satırda sonuç ayırıcısız bir ondalık tam sayı olsun. Aşağıdaki biçimi kullan.

CEVAP: <kuruş>
