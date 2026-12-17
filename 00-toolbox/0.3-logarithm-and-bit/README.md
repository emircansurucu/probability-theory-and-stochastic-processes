# 0.3 Logarithm (logaritma) ve bit

Olasılıkta ve yapay zekâda logaritma her yerde: log-likelihood (log-olabilirlik), cross-entropy loss (çapraz entropi kaybı), entropy (entropi), desibel, büyüme hızları. Sebebi üç özelliği: çarpımı toplamaya çeviriyor, çok büyük ve çok küçük sayıları yönetilebilir aralığa getiriyor, ve bilginin doğal ölçüsü. Hocanın ilk derste kutu içine aldığı entropy formülü $H = -\sum p_i \log p_i$ bu başlığın sonunda anlamlı hale geliyor.

Bu başlık Modül 7'deki information theory'nin (bilgi kuramı) zeminini hazırlıyor: bir olayın taşıdığı bilginin neden $\log(1/p)$ olmak zorunda olduğunu türetiyor ve "bit"in hem bir bellek birimi hem bir bilgi birimi olmasının farkını gösteriyor. Son alt başlık, hocanın 10 Ekim notundaki büyüme hızları sıralamasını ve "curse of dimensionality" (boyut laneti) vurgusunu açıyor.

**Etiketler:** [H 3 Eki, 10 Eki, 24 Eki, 12 Ara] · [+]

## Alt başlıklar

- [0.3.1 Logaritmanın kuralları ve neden log-likelihood](0.3.1-logarithm-rules.md): çarpımdan toplama, taban değiştirme, desibel, underflow, log-sum-exp, Jensen
- [0.3.2 Bit ve bilgi](0.3.2-bit-and-information.md): evet/hayır soruları, $\log_2(1/p)$'nin türetilmesi, bit/nat, entropy'ye ilk bakış, sıkıştırma
- [0.3.3 Büyüme hızları ve curse of dimensionality](0.3.3-growth-rates.md): $\ln n \prec n \prec n\ln n \prec n^2 \prec e^n \prec n! \prec n^n$, yüksek boyutta hacim, algoritma maliyetleri

[← 0.2 Integration tools](../0.2-integration-tools/README.md) · [0.4 Linear algebra →](../0.4-linear-algebra/README.md)
