# Modül 6 — Estimation ve learning theory (kestirim ve öğrenme teorisi)

Veriden bilinmeyeni tahmin etmek: istatistikte buna estimation (kestirim), AI'da "training" (eğitim) deniyor. Bu modül iki dünyanın aynı şeyi konuştuğunu gösteriyor. Maximum likelihood (en çok olabilirlik) bir modeli eğitmenin standart yolu; cross-entropy loss onun bir başka yazılışı. Regularization (düzenlileştirme) ise aslında bir prior seçmek.

Modülün sonunda AI tartışmalarının merkezindeki soruya geliniyor: bir model neden sadece ezberlemekle kalmayıp gerçekten öğrenir? Bias–variance decomposition (ayrışım) ve generalization (genelleme) bu sorunun matematiksel çerçevesi.

**Kaynaklar:** P Bl.8, F; hocanın 17 Eki, 7 Kas, 14 Kas, 21 Kas ve 12 Ara notları, multivariate Gaussian notu.

## Başlıklar

- 6.1 Estimator, bias, consistency
- 6.2 Maximum likelihood
- 6.3 MAP, conjugate prior, rule of succession
- 6.4 Fisher information ve Cramér–Rao lower bound
- 6.5 Mean squared error, linear estimator, orthogonality principle
- 6.6 Measurement fusion
- 6.7 Hypothesis testing (opsiyonel)
- 6.8 Bias–variance decomposition, Hoeffding inequality ve generalization
