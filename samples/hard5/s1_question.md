# Rezervasyon şeritleri

Bir şeridin hücreleri soldan sağa `0, …, n-1` diye numaralı. Hücre `i` için `a[i]` bir tam sayı, `t[i]` ise 0, 1 veya 2 değerli bir etikettir. Şeride tam `k` rezervasyon yerleştirilecektir. Bir yerleşim, soldan sağa sıralanmış `[l_j, r_j)` aralıklarından oluşur ve `j` 1’den başlar. Her aralık için `0 <= l_j < r_j <= n` gerekir.

Her `j` için `kurallar[(j-1) % 2]` içindeki `(d_min, d_max, s_min, s_max)` dörtlüsünü kullan. `r_j-l_j` değeri `[d_min,d_max]` içinde, `a[l_j] + … + a[r_j-1]` değeri ise `[s_min,s_max]` içinde olmalıdır. İki sınır da dahildir.

Art arda gelen aralıklar için, `j >= 2` iken `b = l_j-r_{j-1}` olsun. `g_min <= b <= g_max` ve `b % 2 == j % 2` şartları birlikte sağlanmalıdır. Dolayısıyla sıfır boşluğa yalnızca çift numaralı rezervasyondan önce ve `g_min == 0` iken izin verilir. İlk aralığın önündeki ve son aralığın arkasındaki hücreler serbesttir.

Yerleşimin imzası, bütün aralıklar için `t[l_j] + 2*t[r_j-1]` değerlerinin toplamının 3’e bölümünden kalandır. Yalnız imzası `hedef` olan yerleşimleri say. Aralık sınırlarından herhangi biri farklıysa iki yerleşim farklıdır. Sonucu `1_000_000_007` ile mod al.

Aşağıdaki Python fonksiyonunu yaz.

```python
def rezervasyon_say(a, t, k, kurallar, g_min, g_max, hedef):
    ...
```

- `1 <= n <= 12000`, `1 <= k <= 9`, `len(a) == len(t) == n`, `-10**6 <= a[i] <= 10**6`.
- `kurallar` iki `tuple` içeren bir listedir. Her dörtlü için `1 <= d_min <= d_max <= n` ve `-10**12 <= s_min <= s_max <= 10**12`.
- `0 <= g_min <= g_max <= n` ve `0 <= hedef < 3`.
- Fonksiyon bir `int` döndürmeli. Girdi okuma veya çıktı yazma yapma. Modüllerden yalnızca `bisect`, `collections`, `functools`, `heapq`, `itertools`, `math` ve `operator` içindeki olağan algoritma yardımcıları kullanılabilir. Yardımcı fonksiyonlar desteklenir. Sınıf tanımı ve dosya erişimi yoktur.
- Büyük gizli girdilerin her biri için süre sınırı 6 saniyedir. Çözümün zaman ve bellek karmaşıklığını kısaca açıkla.

Çalıştırılacak bütün kaynak tek bir `python` kod bloğunda ve en fazla 64 KiB olmalı. Yanıtın son satırını aşağıdaki gibi yaz.

CEVAP: KOD
