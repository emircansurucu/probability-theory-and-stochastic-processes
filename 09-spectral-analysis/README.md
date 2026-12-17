# Modül 9 — Spectral analysis (spektral analiz)

Bir random process'e (rastgele süreç) frekans tarafından bakmak. Power spectral density (güç spektral yoğunluğu) bir sürecin enerjisinin hangi frekanslara dağıldığını gösteriyor; white noise (beyaz gürültü) her frekansta eşit, colored noise (renkli gürültü) ise bazı frekanslarda yoğun.

Modülün çekirdeği, hocanın üzerinde en çok durduğu yapılardan biri: autocorrelation matrix (otokorelasyon matrisi). Onun eigenvalue'ları (özdeğer) sinyali gürültüden ayırıyor; PCA, MUSIC ve ESPRIT hep bu fikre dayanıyor. Modül Allan variance ile bitiyor, yani bir IMU'nun gürültüsünün nasıl karakterize edildiğiyle. Burası doğrudan GNC (güdüm, seyrüsefer ve kontrol) tarafına açılan kapı.

**Kaynaklar:** Hy Bl.3 ve 8, P Bl.11–12; hocanın 3 Eki, 17 Eki, 31 Eki, 14 Kas, 21 Kas, 28 Kas ve 5 Ara notları, tahtadaki autocorrelation matrix çözümleri.

## Başlıklar

- 9.1 White noise ve colored noise
- 9.2 Power spectral density ve Wiener–Khinchin theorem
- 9.3 LTI sistemden geçen süreç
- 9.4 Sinusoid in noise: WSS mi değil mi?
- 9.5 Autocorrelation matrix
- 9.6 Subspace methods: PCA, SVD, MUSIC, ESPRIT, Karhunen–Loève
- 9.7 Time–frequency uncertainty
- 9.8 AR, MA ve ARMA models
- 9.9 Allan variance ve IMU noise characterization
