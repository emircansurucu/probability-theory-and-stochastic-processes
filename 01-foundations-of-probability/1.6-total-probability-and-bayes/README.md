# 1.6 Law of total probability (toplam olasılık yasası) ve Bayes' theorem (Bayes teoremi)

Olasılık kuramının en çok kullanılan iki aracı. Toplam olasılık yasası, bir olayın olasılığını "durumlara bölüp" hesaplamanın yolu: önce hangi durumda olduğumuza, sonra o durumda olayın olasılığına bak, ağırlıklı topla. Bayes teoremi bu hesabı tersine çeviriyor: olay gerçekleştiyse, hangi durumdaydık? Hocanın deyişiyle "reverse conditioning" (ters koşullama).

Hocanın 17 ve 31 Ekim dersleri ve tahtaları bu başlığın örnekleriyle dolu: kiralık araba firmaları, öğrencinin soruyu bilip bilmediği, tıbbi test ve confusion matrix. Hoca Kalman filtresini de "recursive Bayes" diye tanıtıyor. Bu başlık o örnekleri tek tek çözüyor (notlardaki bir hesap hatası dahil), base-rate fallacy'nin neden bu kadar tehlikeli olduğunu sayılarla gösteriyor ve Bayes'i log-odds diliyle, yani lojistik regresyonun ve occupancy grid'lerin dilinde, yeniden yazıyor.

**Etiketler:** [H 17 Eki, 31 Eki] · [H tahta] · `P` Bl.2 · `KY` Bl.1

## Alt başlıklar

- [1.6.1 Toplam olasılık yasası](1.6.1-total-probability.md): parçalanış ve ağırlıklı toplam, kiralık araba ve öğrenci örnekleri, Simpson paradoksu
- [1.6.2 Bayes teoremi](1.6.2-bayes-theorem.md): prior, likelihood, evidence, posterior; tıbbi test; ardışık güncelleme; Gaussian Bayes ve Kalman'ın özü
- [1.6.3 Base-rate fallacy ve confusion matrix](1.6.3-base-rate-and-confusion-matrix.md): precision, recall, specificity, accuracy; nadir olaylarda yanlış alarmlar
- [1.6.4 Odds ve log-odds](1.6.4-odds-and-log-odds.md): likelihood ratio, toplanan kanıt, sigmoid ve lojistik regresyon, occupancy grid

[← 1.5 Conditional probability ve independence](../1.5-conditional-probability-and-independence/README.md) · [1.7 Bernoulli trials →](../1.7-bernoulli-trials/README.md)
