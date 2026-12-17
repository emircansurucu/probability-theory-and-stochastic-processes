# Modül 13 — Optimization (optimizasyon): öğrenmenin matematiği

AI'ın matematiği iki ayak üstünde duruyor: probability (olasılık), modelin neyi temsil ettiğini söylüyor; optimization ise modelin nasıl öğrendiğini. Bu modül ikinci ayağı kuruyor: gradient descent (gradyan iniş), SGD ve gradient'in otomatik olarak nasıl hesaplandığı.

Modülde iki önemli köprü var. Birincisi, SGD'nin gürültüsü bir stochastic process olarak okunabiliyor; Langevin dynamics ile optimization ve sampling (örnekleme) aynı denklemde buluşuyor. İkincisi, hocanın ilk derste andığı dual numbers (dual sayılar, a + bε, ε² = 0), aslında automatic differentiation'ın (otomatik türev) forward mode'u. Hocanın "nasıl gradient'ten kurtarırız" sorusu da buradan açılıyor.

**Kaynaklar:** Bishop & Bishop; hocanın 3 Eki, 19 Ara ve 26 Ara notları.

## Başlıklar

- 13.1 Gradient descent ve SGD
- 13.2 SGD noise ve Langevin dynamics
- 13.3 Automatic differentiation ve backpropagation
- 13.4 Backpropagation'a alternatifler ve gradient-free learning
