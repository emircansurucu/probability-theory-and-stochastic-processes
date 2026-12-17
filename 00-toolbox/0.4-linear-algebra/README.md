# 0.4 Linear algebra (lineer cebir)

Olasılık tek bir random variable (rastgele değişken) ile kalmıyor: bir lidar noktası üç koordinat, bir tracker'ın durumu konum ve hız, bir sinyalin $p+1$ ardışık örneği, bir sinir ağının milyonlarca parametresi. Bunların ortak davranışını covariance matrix (kovaryans matrisi) ve autocorrelation matrix (özilinti matrisi) özetliyor ve bu matrislerin özellikleri olasılıktan geliyor: simetrik (ya da Hermitian), positive semi-definite (pozitif yarı tanımlı). Hocanın 21 Kasım notunda bir dizi matrisin "autocorrelation matrisi olabilir mi?" diye kontrol edilmesi ve 28 Kasım notundaki subspace (altuzay) yöntemleri, SVD, PCA ve MUSIC bu başlığın araçlarıyla okunuyor.

Başlık dört adımda ilerliyor: önce bir matrisin "değiştirmediği doğrultular" olan eigenvector'lar (özvektör), sonra simetrik matrislerin bu doğrultuların birbirine dik olduğu özel dünyası, sonra olasılığın matrislere getirdiği pozitiflik koşulu, son olarak her matrise uygulanan singular value decomposition (tekil değer ayrışımı, SVD).

**Etiketler:** [H 21 Kas, 28 Kas] · [H tahta] · `Hy` Bl.3, Bl.8 · [+]

## Alt başlıklar

- [0.4.1 Eigenvalue ve eigenvector](0.4.1-eigenvalues.md): yönü değişmeyen vektörler, karakteristik polinom, kuvvetler ve kararlılık, non-normal matrislerde geçici büyüme
- [0.4.2 Symmetric ve Hermitian matrisler](0.4.2-symmetric-and-hermitian.md): kompleks sayılar, reel eigenvalue'lar, dik eigenvector'lar, spectral decomposition
- [0.4.3 Positive semi-definite matrisler](0.4.3-positive-semi-definite.md): quadratic form, testler, covariance neden PSD, hocanın matris kontrolleri
- [0.4.4 Singular value decomposition](0.4.4-svd.md): döndür–ölçekle–döndür, düşük rank yaklaşımı, PCA, LoRA

[← 0.3 Logarithm ve bit](../0.3-logarithm-and-bit/README.md) · [0.5 Fourier, convolution, delta →](../0.5-fourier-convolution-delta/README.md)
