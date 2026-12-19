# 2.5 Markov, Chebyshev ve Jensen eşitsizlikleri

Çoğu zaman bir random variable'ın distribution'ını tam bilmiyoruz; elimizde yalnızca ortalaması ya da variance'ı var. Bu bilgiyle olasılıklar hakkında ne söyleyebiliriz? Markov ve Chebyshev eşitsizlikleri cevabı veriyor: kuyruk olasılıkları için, dağılım ne olursa olsun geçerli üst sınırlar. Sınırlar genellikle gevşek, ama hiçbir varsayım gerektirmedikleri için büyük sayılar yasasının (Modül 5) ve öğrenme kuramındaki genelleme sınırlarının (6.8) başlangıç noktası.

Jensen eşitsizliği farklı bir soruya cevap veriyor: bir function'ın ortalaması ile ortalamanın function'ı arasındaki fark hangi yönde? Bu soru 2.4.1'den beri karşımıza çıkıyordu ($E[X^2] \ge (E[X])^2$, log dönüşümünün geri dönüşüm yanlılığı). Jensen'in yapay zekâdaki en önemli kullanımı, VAE'lerin ve diffusion modellerinin eğitim hedefi olan ELBO'nun (evidence lower bound) türetilmesi.

**Etiketler:** `P` Bl.5 · `KY` Bl.3 · [+]

## Alt başlıklar

- [2.5.1 Markov eşitsizliği](2.5.1-markov.md): yalnızca ortalamadan kuyruk sınırı, sıkılık, ilk moment yöntemi, Chernoff'a giriş
- [2.5.2 Chebyshev eşitsizliği](2.5.2-chebyshev.md): variance'tan sınır, 68–95–99.7 ile karşılaştırma, örnek sayısı hesabı, büyük sayılar yasasına giriş
- [2.5.3 Jensen eşitsizliği ve ELBO](2.5.3-jensen-and-elbo.md): konveks fonksiyonlar, ortalama hız, log-normal yanlılığı, ELBO ve KL

[← 2.4 Expectation ve moments](../2.4-expectation-and-moments/README.md) · [2.6 MGF ve characteristic function →](../2.6-mgf-and-characteristic-function/README.md)
