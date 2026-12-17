# Modül 5 — Limit theorems ve sampling (limit teoremleri ve örnekleme)

Çok sayıda random variable'ın (rastgele değişken) ortalaması ve toplamı nasıl davranır? Law of large numbers (büyük sayılar yasası) ortalamanın gerçek değere yakınsadığını, central limit theorem (merkezi limit teoremi) ise toplamın hangi distribution'dan başlarsa başlasın Gaussian'a yaklaştığını söylüyor.

Bu iki teorem simulation'ın (simülasyon) neden işe yaradığını da açıklıyor. Monte Carlo yöntemi bir integral'i rastgele örneklerin ortalamasıyla hesaplar; SGD (stochastic gradient descent) de gerçek gradient yerine küçük bir mini-batch'in ortalamasını kullanır. İkisi de bu modüldeki sonuçlara güvenir.

**Kaynaklar:** P Bl.7, KY Bl.5; hocanın 17 Eki, 31 Eki, 7 Kas ve 28 Kas notları.

## Başlıklar

- 5.1 Modes of convergence
- 5.2 Law of large numbers
- 5.3 Central limit theorem ve De Moivre–Laplace
- 5.4 Monte Carlo method ve random number generation
- 5.5 Importance sampling ve rejection sampling (opsiyonel)
