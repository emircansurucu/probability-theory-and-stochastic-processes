# 0.2 Integration tools (integral araçları)

Olasılıkta neredeyse her büyüklük bir integral (integral): bir density'nin (yoğunluk) toplamının 1 olması, expected value (beklenen değer), variance (varyans), cumulative distribution function (birikimli dağılım fonksiyonu, CDF), moment generating function (moment üreten fonksiyon, MGF). Bu integrallerin büyük çoğunluğu üç araçla hesaplanıyor: change of variables (değişken değiştirme), integration by parts (kısmi integrasyon) ve iki "hazır sonuç": Gaussian integral (Gauss integrali) ile Gamma function (Gamma fonksiyonu).

Bu başlık o araçları, olasılıkta nerede kullanıldıklarını göstererek kuruyor. Değişken değiştirmedeki "esneme çarpanı" ileride bir random variable'ı (rastgele değişken) dönüştürünce density'nin nasıl değiştiğini, çok boyutta Jacobian'ı ve yapay zekâdaki normalizing flow'ları açıklayacak. Gaussian integral normal distribution'ın (normal dağılım) $1/\sqrt{2\pi}$ sabitini, Gamma function ise Gamma, Erlang, Beta ve chi-square distribution'ların sabitlerini veriyor. Başlığın sonunda Stirling formula'yı (Stirling formülü), modül 0'daki üç aracı (Taylor, Gaussian integral, Gamma) birleştirerek türetiyoruz.

**Etiketler:** [H 10 Eki, 31 Eki, 7 Kas] · [H MGF] · [H tahta] · `P` Bl.4–5 · `F` Bl.6

## Alt başlıklar

- [0.2.1 Change of variables ve integration by parts](0.2.1-substitution-and-by-parts.md): esneme çarpanı, density dönüşümü, exponential'ın ortalaması, inverse transform sampling
- [0.2.2 Gaussian integral](0.2.2-gaussian-integral.md): kutupsal koordinat hilesi, $\sqrt{\pi}$, kareye tamamlama, Gaussian MGF ve moment'ler, Box–Muller
- [0.2.3 Gamma function ve Stirling formula](0.2.3-gamma-function.md): faktöriyelin genellemesi, $\Gamma(1/2) = \sqrt\pi$, Beta function, Gamma distribution, Stirling

[← 0.1 Taylor series](../0.1-taylor-series/README.md) · [0.3 Logarithm ve bit →](../0.3-logarithm-and-bit/README.md)
