# Modül 4 — Multivariate random variables (çok boyutlu rastgele değişkenler)

Gerçek dünyada tek başına duran bir random variable (rastgele değişken) nadirdir; bir sensörün x ve y ölçümleri, bir görüntünün pikselleri, bir modelin parametreleri hep birlikte değişir. Bu modül birden fazla random variable'ın birlikte nasıl tanımlandığını gösteriyor: joint distribution (ortak dağılım), correlation (korelasyon) ve conditional expectation (koşullu beklenen değer).

Modülün iki kilit sonucu var. Birincisi, MSE ile eğitilen bir modelin aslında E[Y|X]'i öğrenmeye çalışması. İkincisi, AI'da en çok kullanılan nesne olan multivariate Gaussian (çok değişkenli Gauss): Kalman filter, Gaussian process'ler, VAE ve 3D Gaussian Splatting hep onun üzerine kurulu.

**Kaynaklar:** P Bl.6, KY Bl.4; hocanın 17 Eki, 24 Eki ve 12 Ara notları, multivariate Gaussian notu, conditional expectation slaytı, Ek Ders Notu 2.

## Başlıklar

- 4.1 Joint, marginal ve conditional distribution
- 4.2 Covariance ve correlation coefficient
- 4.3 İki random variable'ın fonksiyonu
- 4.4 Conditional expectation
- 4.5 Multivariate Gaussian ve conditional Gaussian
