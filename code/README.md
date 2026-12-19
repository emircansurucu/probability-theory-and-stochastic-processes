# code — görselleri ve simülasyonları üreten kodlar

Bu klasör, alt başlıklardaki görselleri (`figures/`) ve sayısal doğrulamaları üreten Python kodlarını tutuyor. Klasör yapısı modülleri izliyor: `code/00-toolbox/` Modül 0'ın kodları, `code/07-information-theory/` Modül 7'ninkiler, ve böyle devam ediyor.

Bir görseli değiştirmek ya da yeniden üretmek için ilgili kodu repo kökünden çalıştırmak yeterli:

```bash
python code/00-toolbox/0.1_taylor_figures.py
```

Gereken paketler: `numpy`, `matplotlib`, `pillow`; alt başlıklardaki kısa doğrulama bloklarından bazıları ayrıca `scipy` kullanıyor.

## Modül 0

| Kod | Ürettiği görseller |
| --- | --- |
| [00-toolbox/0.1_taylor_figures.py](00-toolbox/0.1_taylor_figures.py) | 0.1: Taylor kısmi toplamları, sin animasyonu, binomial → Poisson, sonlu fark hatası, iki değişkenli Taylor, quadratic variation |
| [00-toolbox/0.2_integration_figures.py](00-toolbox/0.2_integration_figures.py) | 0.2: inverse transform, Gaussian integral halkaları, Gamma function, Stirling hatası |
| [00-toolbox/0.3_logarithm_figures.py](00-toolbox/0.3_logarithm_figures.py) | 0.3: ln'in içbükeyliği, surprisal ve binary entropy, büyüme hızları, küp içindeki top |
| [00-toolbox/0.4_linear_algebra_figures.py](00-toolbox/0.4_linear_algebra_figures.py) | 0.4: eigen doğrultuları, non-normal geçici büyüme, simetrik elips, quadratic form'lar, SVD düşük rank |
| [00-toolbox/0.5_fourier_figures.py](00-toolbox/0.5_fourier_figures.py) | 0.5: Fourier çiftleri, sıfır dolgu, convolution animasyonu, uniform toplamlar, delta limitleri |

## Modül 1

| Kod | Ürettiği görseller |
| --- | --- |
| [01-foundations-of-probability/1_foundations_figures.py](01-foundations-of-probability/1_foundations_figures.py) | 1.1 subset toplamları mod 5; 1.2 frekans yakınsaması; 1.3 derangement limiti; 1.4 Cantor kümesi; 1.6 PPV ve yaygınlık, log-odds güncellemeleri; 1.7 binomial olasılıklar, en az bir başarı |
