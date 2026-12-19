# 2.6 MGF ve characteristic function

Bir distribution'ın bütün momentlerini tek bir fonksiyonda paketlemek mümkün mü? Moment generating function (MGF, moment üreten fonksiyon) $\Phi(s) = E[e^{sX}]$ bunu yapıyor: türevlerinin $s = 0$'daki değerleri sırayla bütün ham momentleri veriyor. Hoca MGF'lere büyük önem veriyor: iki ek ders notu (MGF1, MGF2) bunlara ayrılmış, ve 7 Kasım notunda "MGF'ler elle çıkartılmalıdır, summation'lar bilinmelidir" uyarısı var.

MGF'nin bir zaafı var: bazı dağılımlarda (Cauchy, log-normal) var olmuyor. Characteristic function (karakteristik fonksiyon) $\varphi(\omega) = E[e^{j\omega X}]$, yani density'nin Fourier dönüşümü, her dağılım için var ve 0.5'teki Fourier araçlarını olasılığa taşıyor. Başlığın sonunda iki fonksiyonun asıl gücünü görüyoruz: bağımsız random variable'ların toplamında convolution'ı çarpıma çeviriyorlar, ve logaritmaları (cumulant'lar) toplanıyor. Bu, Modül 5'teki central limit theorem'in ispatının iskeleti.

**Etiketler:** [H MGF] · [H 24 Eki] · [H 7 Kas] · [H tahta] · `P` Bl.5 · `KY` Bl.3

## Alt başlıklar

- [2.6.1 Moment generating function](2.6.1-mgf.md): $E[e^{sX}]$, türevlerden momentler, hocanın MGF1/MGF2 notları (Bernoulli, binomial, Poisson, Gamma), MGF'nin olmadığı durumlar
- [2.6.2 Characteristic function](2.6.2-characteristic-function.md): density'nin Fourier dönüşümü, her zaman var, Cauchy'nin $e^{-\lvert\omega\rvert}$'si, Bochner ve random Fourier features
- [2.6.3 Tek belirleme, toplamlar ve cumulant'lar](2.6.3-uniqueness-sums-cumulants.md): convolution → çarpım, Poisson ve Gauss toplamları, Erlang, cumulant'ların toplanması, CLT'ye giden yol

[← 2.5 Eşitsizlikler](../2.5-inequalities/README.md) · [Modül 2 →](../README.md)
