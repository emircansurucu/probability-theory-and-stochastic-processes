# 1.5 Conditional probability (koşullu olasılık) ve independence (bağımsızlık)

Bilgi geldikçe olasılıklar değişir. Bir lidar tespiti geldiğinde engel olasılığı artar; yağmur yağdığını öğrenince yanlış alarm olasılığı artar. Koşullu olasılık bu değişimin kuralı: yeni bilgi örnek uzayını daraltıyor ve olasılıklar o daralmış uzayda yeniden ölçeklendiriliyor. Bağımsızlık ise bilginin hiçbir şeyi değiştirmediği özel durum.

Hocanın 17 Ekim dersinde ve tahtasında bu iki kavram toplam olasılık ve Bayes'in hemen öncesinde: $P(A \cap B) = P(B)P(A \mid B) = P(A)P(B \mid A)$, bağımsızlık $P(A \cap B) = P(A)P(B)$, ve CLT tahtasındaki "bütün random variable'lar karşılıklı bağımsız" varsayımı. Bu başlık o tanımları kuruyor, en sık yapılan iki hatayı (bağımsızlığı ayrıklıkla karıştırmak ve ikişerli bağımsızlığı yeterli sanmak) gösteriyor, koşullu bağımsızlıkla Naive Bayes'ten Kalman filtresine uzanıyor ve koşullu olasılığın meşhur tuzaklarıyla bitiyor.

**Etiketler:** [H 17 Eki] · [H tahta] · `P` Bl.2 · `KY` Bl.1 · [+]

## Alt başlıklar

- [1.5.1 Koşullu olasılık](1.5.1-conditional-probability.md): tanım, örnek uzayını daraltmak, çarpım ve zincir kuralı, dil modelleri
- [1.5.2 Bağımsızlık](1.5.2-independence.md): tanım, bağımsız ≠ ayrık, ikişerli ve karşılıklı bağımsızlık
- [1.5.3 Koşullu bağımsızlık](1.5.3-conditional-independence.md): Naive Bayes, Markov özelliği, sensör füzyonu, explaining away
- [1.5.4 Koşullu olasılığın tuzakları](1.5.4-paradoxes.md): Monty Hall, iki çocuk problemi, "salı günü doğan oğlan"

[← 1.4 σ-algebra ve probability space](../1.4-sigma-algebra-and-probability-space/README.md) · [1.6 Total probability ve Bayes →](../1.6-total-probability-and-bayes/README.md)
