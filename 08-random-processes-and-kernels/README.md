# Modül 8 — Random processes ve kernel methods (rastgele süreçler ve kernel yöntemleri)

Zamanla değişen rastgelelik: bir IMU'nun saniyeler boyunca okuduğu gürültü, bir hisse fiyatı, bir konuşma sinyali. Random process (rastgele süreç), zamanla indekslenmiş bir random variable ailesidir. Bu modül onu tanımlamanın temel araçlarını kuruyor: autocorrelation (otokorelasyon), stationarity (durağanlık) ve ergodicity (ergodiklik).

Modülün son başlığı kernel methods (kernel yöntemleri). Bir Gaussian process'i (Gauss süreci) tanımlayan covariance function (kovaryans fonksiyonu) aslında bir kernel'dir. Hocanın ilk derste andığı "kernel trick" de buraya bağlanıyor; transformer'lardaki attention da bir kernel ağırlıklı ortalama olarak okunabiliyor.

**Kaynaklar:** P Bl.9, Hy Bl.3; hocanın 3 Eki, 10 Eki, 7 Kas ve 14 Kas notları, tahtadaki random process tanımları.

## Başlıklar

- 8.1 Random process tanımı
- 8.2 Mean, autocorrelation, autocovariance, cross-correlation
- 8.3 SSS ve WSS
- 8.4 Ergodicity
- 8.5 Gaussian processes
- 8.6 Independent ve stationary increments
- 8.7 Kernel methods
