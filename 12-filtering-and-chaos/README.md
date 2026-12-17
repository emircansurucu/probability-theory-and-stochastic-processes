# Modül 12 — Filtering ve chaos (filtreleme ve kaos)

Gürültülü ölçümden bir sistemin gerçek durumunu kestirmek: Wiener filter'dan LMS ve RLS'e, oradan Kalman filter'a uzanan yol. Kalman filter burada bir formül listesi olarak değil, recursive Bayes (tekrarlı Bayes) olarak kuruluyor; yani Modül 1'deki Bayes' theorem'in her ölçümde yeniden uygulanması. Bu bakış, EKF ve UKF gibi nonlinear (doğrusal olmayan) versiyonları da anlaşılır kılıyor.

Modülün ikinci yarısı hocanın final sorusu: bir sinyal random walk mu, yoksa chaos (kaos) mu? Chaos deterministic (belirlenimci) ama unpredictable (öngörülemez). Bu ikisini ayırmanın yolu, bir model kurup residual'a (artık) bakmak: residual white noise (beyaz gürültü) ise süreç rastgele, değilse deterministic bir yapı saklıyor.

**Kaynaklar:** Hk, P Bl.13; hocanın 3 Eki, 17 Eki, 21 Kas ve 19 Ara notları, tahtadaki Kalman ve "RW vs chaos" çözümleri.

## Başlıklar

- 12.1 Wiener filter
- 12.2 LMS ve RLS
- 12.3 Kalman filter = recursive Bayes
- 12.4 EKF, UKF, adaptive ve SVD-based Kalman
- 12.5 Residual analysis: noise mu, chaos mu?
- 12.6 Chaos: Poincaré, Lorenz attractor, Lyapunov exponent
