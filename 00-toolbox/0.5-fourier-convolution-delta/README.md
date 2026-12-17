# 0.5 Fourier transform, convolution (konvolüsyon), Dirac delta

Bu başlık olasılık ile sinyal işleme arasındaki köprü. Üç araç birbirine bağlı: Fourier transform (Fourier dönüşümü) bir sinyali frekanslarına ayırıyor; convolution iki fonksiyonu "kaydırıp çarpıp toplayarak" birleştiriyor ve Fourier dünyasında sıradan bir çarpıma dönüşüyor; Dirac delta ise convolution'ın birim elemanı, kesikli olasılıkların density'si ve white noise'un (beyaz gürültü) autocorrelation'ı.

Olasılıktaki karşılıkları doğrudan: bağımsız iki random variable'ın (rastgele değişken) toplamının density'si convolution (hocanın 17 Ekim notu), bu yüzden central limit theorem (merkezi limit teoremi) Fourier dünyasında bir çarpımın limiti; bir random variable'ın characteristic function'ı (karakteristik fonksiyon) density'sinin Fourier transform'u; bir sürecin power spectral density'si (güç spektral yoğunluğu) autocorrelation'ının Fourier transform'u (Modül 9). Hocanın sürekli vurguladığı zaman–frekans belirsizliği ($\text{TR}\cdot\text{FR} \geq 1/4\pi$) ve "Schwartz distribution — finalde" notu da bu başlıkta yerini buluyor.

**Etiketler:** [H 17 Eki, 14 Kas, 28 Kas, 5 Ara, 19 Ara] · [H tahta] · `P` Bl.5, Bl.9 · `Hy` Bl.3

## Alt başlıklar

- [0.5.1 Fourier transform](0.5.1-fourier-transform.md): tanım ve gösterimler, rect ↔ sinc, Gaussian ↔ Gaussian, $e^{-a|t|}$, Parseval, DTFT, zaman–frekans belirsizliği
- [0.5.2 Convolution](0.5.2-convolution.md): çevir ve kaydır, bağımsız toplamın density'si, convolution theorem, rect ∗ rect = üçgen → Gaussian
- [0.5.3 Dirac delta](0.5.3-dirac-delta.md): daralan darbelerin limiti, sifting, basamağın türevi, distribution, Kronecker delta, white noise

[← 0.4 Linear algebra](../0.4-linear-algebra/README.md) · [Modül 1 →](../../01-foundations-of-probability/README.md)
