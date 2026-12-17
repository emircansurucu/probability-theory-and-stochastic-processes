# Modül 7 — Information theory (bilgi teorisi)

Uncertainty (belirsizlik) ölçülebilir mi? Claude Shannon 1948'de bunun bir sayıyla ölçülebildiğini gösterdi: entropy (entropi). Bu modül o sayıyı sıfırdan kuruyor: bir olayın ne kadar "şaşırtıcı" olduğundan başlayıp ortalama şaşkınlığa, oradan da iki distribution arasındaki farkı ölçen KL divergence'a (KL ıraksaması) varıyor.

AI'daki loss function'ların (kayıp fonksiyonu) çoğu bu modülden çıkıyor. Bir sınıflandırıcı cross-entropy (çapraz entropi) ile eğitilir, VAE'ler KL divergence ile düzenlenir, decision tree'ler (karar ağacı) information gain (bilgi kazancı) ile dallanır. Hocanın tek bir derste derinliklerine indiği konu bu.

**Kaynaklar:** P Bl.14, MacKay, Cover & Thomas; hocanın 10 Eki, 24 Eki ve 12 Ara notları, tahtadaki mutual information ve channel capacity.

## Başlıklar

- 7.1 Information = −log p
- 7.2 Shannon entropy ve binary entropy
- 7.3 Joint ve conditional entropy, chain rule
- 7.4 Mutual information
- 7.5 KL divergence ve cross-entropy
- 7.6 Differential entropy ve maximum entropy principle
- 7.7 Channel capacity, coding, Hamming distance
- 7.8 Thermodynamic entropy ile bağ
