# Modül 2 — Random variables (rastgele değişkenler)

Random variable (rastgele değişken) aslında ne rastgele ne de değişken: her outcome'a (sonuç) bir sayı atayan sıradan bir function'dır (fonksiyon). Bu modül o function'ı tanımlamak için gereken araçları kuruyor: CDF, PMF, PDF ve onları birkaç sayıya özetleyen moments (momentler).

AI tarafında bu araçlar her yerde. Bir modelin çıktısı bir distribution'dır (dağılım), loss function'lar (kayıp fonksiyonu) expectation (beklenen değer) olarak yazılır, VAE'nin temelindeki ELBO ise Jensen inequality'den (Jensen eşitsizliği) türetilir.

**Kaynaklar:** P Bl.4–5, KY Bl.3; hocanın 10 Eki, 24 Eki, 7 Kas ve 5 Ara notları, MGF ek notları.

## Başlıklar

- [2.1 Random variable bir function'dır](2.1-random-variable-as-function/README.md)
- [2.2 CDF, PMF, PDF](2.2-cdf-pmf-pdf/README.md)
- [2.3 Function of a random variable ve Jacobian](2.3-function-of-a-random-variable/README.md)
- [2.4 Expectation, variance, moments, skewness, kurtosis](2.4-expectation-and-moments/README.md)
- [2.5 Markov, Chebyshev ve Jensen inequalities](2.5-inequalities/README.md)
- [2.6 Moment generating function ve characteristic function](2.6-mgf-and-characteristic-function/README.md)
