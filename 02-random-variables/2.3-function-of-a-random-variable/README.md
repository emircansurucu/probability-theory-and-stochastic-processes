# 2.3 Y = g(X) ve Jacobian

Bir random variable'ı bir function'dan geçirince yeni bir random variable çıkıyor (2.1.3); sorulması gereken, onun distribution'ının ne olduğu. Discrete durumda cevap basit: ters görüntüdeki kütleleri topla (2.2.2). Continuous durumda density'nin nasıl değiştiğini bulmak gerekiyor ve cevap 0.2.1'de gördüğümüz "lastik cetvel" kuralı: dönüşümün ekseni nerede gerdiyse density orada inceliyor, gerilme miktarı türev (çok boyutta Jacobian determinant).

0.2.1 bu kuralı bir integral tekniği olarak kurmuştu ve inverse transform sampling ile exponential sayılar üretmişti. Bu başlık aynı kuralı olasılık diliyle, genel haliyle kuruyor: önce her zaman işe yarayan CDF yöntemini ve monoton dönüşümleri, sonra monoton olmayan dönüşümlerde dalların toplanmasını, en son da herhangi bir distribution'ı uniform'dan üretmeyi ve yapay zekâdaki normalizing flow'ları.

**Etiketler:** [H 24 Eki] · [H tahta] · `P` Bl.5 · `KY` Bl.3 · [+]

## Alt başlıklar

- [2.3.1 CDF yöntemi ve monoton dönüşümler](2.3.1-cdf-method.md): $F_Y$'yi $F_X$'ten bulmak, lineer dönüşüm, z-score, reparameterization, $1/X$'in kalın kuyruğu
- [2.3.2 Jacobian ve monoton olmayan dönüşümler](2.3.2-jacobian.md): dalların toplamı, $X^2$ ve chi-square, rastgele fazlı sinüs, tracker'larda NIS testi
- [2.3.3 Inverse transform, PIT ve normalizing flows](2.3.3-inverse-transform-and-flows.md): $Q(U)$ her distribution'ı üretir, $F(X)$ uniform'dur, log-det Jacobian ile density modelleme

[← 2.2 CDF, PMF, PDF](../2.2-cdf-pmf-pdf/README.md) · [2.4 Expectation ve moments →](../2.4-expectation-and-moments/README.md)
