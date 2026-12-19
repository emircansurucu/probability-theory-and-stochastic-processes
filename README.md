# Probability Theory and Stochastic Processes — Olasılıktan Yapay Zekâya

Bu repo, İTÜ'deki KOM505E *Probability Theory and Stochastic Processes* (Olasılık Kuramı ve Rastlantı Süreçleri) dersi üzerine kurulmuş kişisel bir çalışma reposu. Dersi Prof. Dr. Mustafa Doğan veriyor. Amaç sınav değil: artificial intelligence (yapay zekâ, AI) dünyasının matematiğini, biriyle tartışabilecek düzeyde anlamak.

Hoca her derste konuyu AI'a bağlıyor; bu repo o bağlantıları sistemli hale getiriyor. Hocanın anlatımı, kitaplar ve eksik kalan konular tek bir öğrenme yolunda birleşiyor: olasılığın temelinden başlayıp random processes (rastgele süreçler), Itô calculus (Itô hesabı) ve information theory (bilgi teorisi) üzerinden diffusion models (difüzyon modelleri) ve sheaf neural networks (sheaf sinir ağları) gibi modern modellere varıyor.

## Nasıl okunur

Repo üç seviyeli. Her modül bir klasör, her başlık onun altında bir klasör, her alt başlık da bir markdown dosyası. Başlık klasörleri konu işlendikçe açılıyor; aşağıdaki programda linki olan başlıklar yazılmış olanlar, kutucuğu işaretli olanlar bitmiş olanlar.

Her alt başlık aynı sırayla ilerliyor. Önce kavramın cevap verdiği bir soruyla başlıyor, sonra sezgiye ve küçük bir elle hesaba geçiyor. Ardından tanım ve adım adım türetme geliyor; görseller, kodla doğrulama, AI bağlantısı ve bir tartışma noktası bunu izliyor. Sonda sorular var; çözümleri katlanabilir bloklarda duruyor, önce kendin dene.

Anlatım Türkçe. Teknik terimler İngilizce yazılıyor; her dosyada bir terim ilk geçtiğinde parantez içinde Türkçesi veriliyor.

Görselleri üreten Python kodları [`code/`](code/) klasöründe. Yazım kuralları [`CLAUDE.md`](CLAUDE.md) dosyasında.

## Etiketler

Program sıralaması hocanın ders tarihine göre değil, öğrenme sırasına göre kuruldu. Her başlığın yanındaki etiket, konunun nereden geldiğini gösteriyor.

| Etiket | Anlamı |
| --- | --- |
| [H 10 Eki] | Hocanın o tarihli ders notu. Notlar 2025 tarihli; hoca 2026'da da aynılarını kullanıyor |
| [H tahta] | 2026 dersindeki tahta fotoğrafı |
| [H MGF], [H MV], [H slayt], [H Ek-1], [H Ek-2] | Hocanın ek notları: MGF örnekleri, multivariate Gaussian notu, conditional expectation slaytı, Ek Ders Notu 1 ve 2 |
| P, KY, F, Hy, Hk | Kitaplar (aşağıda) |
| [+] | Eklenen konu: hoca değinmedi ya da sadece adını andı |
| (opsiyonel) | Atlanabilir; ana yolu kesmez |

## Kaynaklar

Omurga, hocanın 13 ders notu. Kitaplar her modülde derinlik ve alıştırma için devreye giriyor. Hocanın ders sayfası: [web.itu.edu.tr/mustafadogan/kom505e](https://web.itu.edu.tr/mustafadogan/kom505e/).

| Kaynak | Rolü | Modüller |
| --- | --- | --- |
| Hocanın ders notları (3 Eki – 26 Ara 2025) | Anlatım sırası, örnekler, AI bağlantıları | Tümü |
| Hocanın ek notları (MGF, multivariate Gaussian, conditional expectation slaytı, Ek Ders Notu 1 ve 2) | Çözümlü örnekler | 2, 4, 6 |
| **P** — Papoulis & Pillai, *Probability, Random Variables and Stochastic Processes*, 4. baskı (2002) | Ana referans; hocanın akışına en yakın kitap | 1–12 |
| **KY** — Kayran & Yücel, *Olasılık Teorisi ve Stokastik Süreçler* (Papatya Bilim) | Türkçe karşılık | 1–5, 8 |
| **F** — Freund, *Mathematical Statistics*, 5. baskı (1992) | Problem kaynağı; hocanın örneklerinin çoğu bu tarzda | 3–6 |
| **Hy** — Hayes, *Statistical Digital Signal Processing and Modeling* | Random processes, autocorrelation matrix, spectrum | 8–9 |
| **Hk** — Haykin, *Adaptive Filter Theory* | Wiener filter, LMS, RLS, Kalman | 12 |
| MacKay, *Information Theory, Inference, and Learning Algorithms* [+] | Entropy'yi sıfırdan, sezgiyle | 7 |
| Cover & Thomas, *Elements of Information Theory* [+] | Information theory'nin standart kitabı | 7 |
| Särkkä & Solin, *Applied Stochastic Differential Equations*; Øksendal, *Stochastic Differential Equations* [+] | Itô calculus ve SDE'ler | 10–11 |
| Bishop & Bishop, *Deep Learning: Foundations and Concepts* (2024) [+] | Modern AI'ın olasılıksal anlatımı | 13–14 |
| Syllabus'taki diğerleri: Yates & Goodman, Hsu (Schaum's), Leon-Garcia, Krishnan | Yedek anlatım ve alıştırma | Gerektikçe |

Modül 14.8 için hocanın araştırma alanındaki makaleler:

- Hansen & Ghrist, *Toward a Spectral Theory of Cellular Sheaves* — [arXiv:1808.01513](https://arxiv.org/abs/1808.01513)
- Hansen & Gebhart, *Sheaf Neural Networks* — [arXiv:2012.06333](https://arxiv.org/abs/2012.06333)
- Barbero et al., *Sheaf Neural Networks with Connection Laplacians* — [arXiv:2206.08702](https://arxiv.org/abs/2206.08702)
- Ribeiro et al., *Cooperative Sheaf Neural Networks* — [arXiv:2507.00647](https://arxiv.org/abs/2507.00647)
- Tu, *Introduction to Sheaf Cohomology* — [arXiv:2206.07512](https://arxiv.org/abs/2206.07512)
- He, Bodnar & Liò, *Sheaf-based Positional Encodings for Graph Neural Networks* (PMLR, 2023)
- Bodnar, *Topological Deep Learning: Graphs, Complexes, Sheaves* (doktora tezi, Cambridge, 2022)

## Program

15 modül, 108 başlık.

### [Modül 0 — Toolbox (araç kutusu)](00-toolbox/)

- [x] [0.1 Series ve Taylor/Maclaurin expansion (seriler ve Taylor/Maclaurin açılımı), tek ve iki değişkenli](00-toolbox/0.1-taylor-series/) [H 5 Ara, 19 Ara]
- [x] [0.2 Integration tools (integral araçları): Gaussian integral, Gamma function, change of variables (değişken değiştirme)](00-toolbox/0.2-integration-tools/) [H 31 Eki]
- [x] [0.3 Logarithm (logaritma) ve bit](00-toolbox/0.3-logarithm-and-bit/) [H 10 Eki] [+]
- [x] [0.4 Linear algebra (lineer cebir): eigenvalue (özdeğer), symmetric/Hermitian matrix, positive semi-definite (pozitif yarı tanımlı), SVD](00-toolbox/0.4-linear-algebra/) [H 21 Kas] [+]
- [x] [0.5 Fourier transform (Fourier dönüşümü), convolution (konvolüsyon), Dirac delta](00-toolbox/0.5-fourier-convolution-delta/) [H 17 Eki]

### [Modül 1 — Foundations of probability (olasılığın temeli)](01-foundations-of-probability/)

- [x] [1.1 Experiment, outcome, event, sample space (deney, sonuç, olay, örnek uzayı); event bir subset (alt küme)](01-foundations-of-probability/1.1-sample-space-and-events/) [H 3 Eki]
- [x] [1.2 Frequentist ve Bayesian interpretation (frekansçı ve Bayesçi yorum)](01-foundations-of-probability/1.2-interpretations/) [P Bl.1] [+]
- [x] [1.3 Kolmogorov axioms (aksiyomlar): complement (tümleyen), P(∅) = 0, inclusion–exclusion (içerme-dışlama)](01-foundations-of-probability/1.3-kolmogorov-axioms/) [H 10 Eki, H tahta]
- [x] [1.4 Countable ve uncountable infinity (sayılabilir ve sayılamaz sonsuzluk), σ-algebra (σ-cebiri), probability space (olasılık uzayı) (Ω, F, P), non-measurable sets (ölçülemeyen kümeler); continuous bir değişkende neden P(X = a) = 0](01-foundations-of-probability/1.4-sigma-algebra-and-probability-space/) [H 3 Eki, 10 Eki] [+]
- [x] [1.5 Conditional probability (koşullu olasılık) ve independence (bağımsızlık)](01-foundations-of-probability/1.5-conditional-probability-and-independence/) [H 17 Eki]
- [x] [1.6 Law of total probability (toplam olasılık) ve Bayes' theorem: prior, likelihood (olabilirlik), posterior; base-rate fallacy (taban oranı yanılgısı), precision/recall](01-foundations-of-probability/1.6-total-probability-and-bayes/) [H 17 Eki, 31 Eki]
- [x] [1.7 Bernoulli trials (Bernoulli denemeleri)](01-foundations-of-probability/1.7-bernoulli-trials/) [P Bl.3]

### [Modül 2 — Random variables (rastgele değişkenler)](02-random-variables/)

- [x] [2.1 Random variable bir function'dır (fonksiyon), X: Ω → ℝ; discrete, continuous, mixed (ayrık, sürekli, karışık)](02-random-variables/2.1-random-variable-as-function/) [H 10 Eki, H tahta]
- [x] [2.2 CDF, PMF, PDF ve özellikleri; "density" (yoğunluk) ve "mass" (kütle) kelimelerinin mekanikten gelişi](02-random-variables/2.2-cdf-pmf-pdf/) [H 10 Eki]
- [x] [2.3 Function of a random variable, Y = g(X), ve Jacobian; normalizing flow modellerinin temeli](02-random-variables/2.3-function-of-a-random-variable/) [P Bl.5] [+]
- [x] [2.4 Expectation (beklenen değer), variance (varyans), raw ve central moments (ham ve merkezi momentler), skewness (çarpıklık), kurtosis (basıklık)](02-random-variables/2.4-expectation-and-moments/) [H 24 Eki, 5 Ara]
- [x] [2.5 Markov, Chebyshev ve Jensen inequalities (eşitsizlikler); Jensen, ELBO'nun türetilmesinde şart](02-random-variables/2.5-inequalities/) [+]
- [x] [2.6 Moment generating function (MGF, moment üreten fonksiyon) ve characteristic function (karakteristik fonksiyon)](02-random-variables/2.6-mgf-and-characteristic-function/) [H MGF, H 7 Kas]

### [Modül 3 — Distributions (dağılımlar) ve hikâyeleri](03-distributions/)

- [ ] 3.1 Discrete distributions (ayrık dağılımlar): Bernoulli, binomial (binomial expansion ile birlikte), geometric, negative binomial, hypergeometric, multinomial [H 31 Eki]
- [ ] 3.2 Poisson: rare events (nadir olaylar) ve binomial'ın limiti [H 10 Eki, 31 Eki]
- [ ] 3.3 Continuous distributions (sürekli dağılımlar): uniform, exponential (memorylessness, hafızasızlık), Gamma/Erlang, Beta, Gaussian [H 10 Eki, 31 Eki, 7 Kas]
- [ ] 3.4 Gaussian'dan türeyenler: Rayleigh, Maxwell, log-normal, Cauchy, chi-squared (χ²) [H 24 Eki, H tahta]
- [ ] 3.5 Risk ve uncertainty modeling (belirsizlik modelleme) dağılımları: Laplace, Weibull, inverse Gamma [H 17 Eki, 26 Ara]
- [ ] 3.6 Dağılımlar arası ilişki haritası: Poisson ↔ exponential ↔ Gamma, uniform → Beta, binomial → Poisson → Gaussian [+]
- [ ] 3.7 Statistical physics (fizikteki istatistikler): Maxwell–Boltzmann, Bose–Einstein, Fermi–Dirac [H 17 Eki, H tahta]
- [ ] 3.8 Heavy tails (kalın kuyruklar) ve outliers (aykırı değerler) [H 14 Kas] [+]

### [Modül 4 — Multivariate random variables (çok boyutlu rastgele değişkenler)](04-multivariate-random-variables/)

- [ ] 4.1 Joint, marginal ve conditional distribution (ortak, marjinal ve koşullu dağılım) [H 24 Eki, H Ek-2]
- [ ] 4.2 Covariance (kovaryans) ve correlation coefficient (korelasyon katsayısı); independence ile uncorrelatedness (ilişkisizlik) aynı şey değil, Gaussian istisna [H MV, H 12 Ara]
- [ ] 4.3 İki random variable'ın fonksiyonu: toplam convolution verir; X + jY'den Rayleigh, uniform phase ve Cauchy çıkar [H 17 Eki, 24 Eki]
- [ ] 4.4 Conditional expectation (koşullu beklenen değer), E[E(Y|X)] = E[Y], law of total variance (toplam varyans kuralı), Wald's identity; MSE ile eğitilen modeller E[Y|X]'i öğrenir [H slayt, H 24 Eki, 31 Eki]
- [ ] 4.5 Multivariate Gaussian (çok değişkenli Gauss) ve conditional Gaussian; örnek: 3D Gaussian Splatting [H MV, H tahta] [+]

### [Modül 5 — Limit theorems ve sampling (limit teoremleri ve örnekleme)](05-limit-theorems-and-sampling/)

- [ ] 5.1 Modes of convergence (yakınsama türleri): in probability, almost surely, mean square, in distribution [+]
- [ ] 5.2 Law of large numbers (büyük sayılar yasası) [H 7 Kas]
- [ ] 5.3 Central limit theorem (merkezi limit teoremi) ve De Moivre–Laplace [H 17 Eki, 31 Eki]
- [ ] 5.4 Monte Carlo method ve random number generation (rastgele sayı üretimi) [H 28 Kas] [P Bl.7]
- [ ] 5.5 Importance sampling ve rejection sampling (opsiyonel) [+]

### [Modül 6 — Estimation ve learning theory (kestirim ve öğrenme teorisi)](06-estimation-and-learning-theory/)

- [ ] 6.1 Estimator (kestirici), bias (yanlılık), consistency (tutarlılık) [P Bl.8]
- [ ] 6.2 Maximum likelihood (en çok olabilirlik) [H 17 Eki, 21 Kas]
- [ ] 6.3 MAP, conjugate prior (eşlenik prior), Laplace's rule of succession (ardışıklık kuralı) [H 7 Kas, H tahta]
- [ ] 6.4 Fisher information (Fisher bilgisi) ve Cramér–Rao lower bound (alt sınır) [H 21 Kas] [+]
- [ ] 6.5 Mean squared error (ortalama karesel hata), linear estimator Ŷ = aX + b, orthogonality principle (ortogonallik ilkesi) [H MV, H 12 Ara]
- [ ] 6.6 Measurement fusion (ölçüm füzyonu): 1/σ² = Σ 1/σᵢ² [H 17 Eki, 14 Kas]
- [ ] 6.7 Hypothesis testing (hipotez testi), kısaca (opsiyonel) [F] [+]
- [ ] 6.8 Bias–variance decomposition (ayrışım), Hoeffding inequality ve generalization (genelleme) [+]

### [Modül 7 — Information theory (bilgi teorisi)](07-information-theory/)

- [ ] 7.1 Information (bilgi) = −log p; neden logaritma, neden bit [H 12 Ara] [+]
- [ ] 7.2 Shannon entropy (Shannon entropisi) ve binary entropy (ikili entropi) eğrisi H(p) [H 10 Eki, 24 Eki, 12 Ara]
- [ ] 7.3 Joint ve conditional entropy (ortak ve koşullu entropi), chain rule (zincir kuralı) [+]
- [ ] 7.4 Mutual information (karşılıklı bilgi); jointly Gaussian için I = −½ ln(1 − r²) [H tahta]
- [ ] 7.5 KL divergence (KL ıraksaması) ve cross-entropy (çapraz entropi) [H 21 Kas] [+]
- [ ] 7.6 Differential entropy (diferansiyel entropi) ve maximum entropy principle (maksimum entropi ilkesi): sabit variance'ta en belirsiz dağılım Gaussian'dır [H 12 Ara]
- [ ] 7.7 Channel capacity (kanal kapasitesi) C = B log₂(1 + S/N), coding (kodlama), Hamming distance [H tahta]
- [ ] 7.8 Thermodynamic entropy (termodinamik entropi) ile bağ: Boltzmann [+]

### [Modül 8 — Random processes ve kernel methods (rastgele süreçler ve kernel yöntemleri)](08-random-processes-and-kernels/)

- [ ] 8.1 Random process (rastgele süreç) = zamanla indekslenmiş random variables; X(t, ξ)'nin dört okunuşu [H 7 Kas, 14 Kas]
- [ ] 8.2 Mean, autocorrelation, autocovariance, cross-correlation (ortalama, otokorelasyon, otokovaryans, çapraz korelasyon) [H 14 Kas, H tahta]
- [ ] 8.3 Strict-sense (SSS) ve wide-sense stationarity (WSS) (katı ve geniş anlamda durağanlık) [H 14 Kas, H tahta]
- [ ] 8.4 Ergodicity (ergodiklik): time average = ensemble average [H 7 Kas]
- [ ] 8.5 Gaussian processes (Gauss süreçleri) [+]
- [ ] 8.6 Independent ve stationary increments (bağımsız ve durağan artımlar) [P Bl.9]
- [ ] 8.7 Kernel methods: kernel trick, positive definite kernels, Gaussian process'te covariance function, attention'ın kernel yorumu [H 3 Eki, 10 Eki, H tahta] [+]

### [Modül 9 — Spectral analysis (spektral analiz)](09-spectral-analysis/)

- [ ] 9.1 White noise (beyaz gürültü) ve colored noise (renkli gürültü): pink, Brown, blue; shot, thermal, flicker [H 3 Eki, 14 Kas]
- [ ] 9.2 Power spectral density (güç spektral yoğunluğu) ve Wiener–Khinchin theorem [H 14 Kas, 28 Kas]
- [ ] 9.3 LTI sistemden geçen süreç: S_y = |H|²·S_x; filtreden geçen white noise renklenir [H tahta]
- [ ] 9.4 Sinusoid in noise (gürültüde sinüzoid): WSS mi değil mi? [H 21 Kas, H tahta]
- [ ] 9.5 Autocorrelation matrix (otokorelasyon matrisi): Toeplitz, Hermitian, positive semi-definite; harmonic + noise yapısı [H 21 Kas, H tahta]
- [ ] 9.6 Subspace methods (altuzay yöntemleri): PCA, SVD, MUSIC, ESPRIT, Karhunen–Loève expansion [H 28 Kas] [Hy Bl.8]
- [ ] 9.7 Time–frequency uncertainty (zaman–frekans belirsizliği); Gaussian, Fourier transform'un eigenfunction'ıdır (özfonksiyon); chirp [H 17 Eki, 14 Kas]
- [ ] 9.8 AR, MA ve ARMA models, innovation (inovasyon), spectral factorization (spektral çarpanlara ayırma) [H 5 Ara] [Hy Bl.3]
- [ ] 9.9 Allan variance (Allan varyansı) ve IMU noise characterization [H 31 Eki]

### [Modül 10 — Key stochastic processes (önemli süreçler)](10-key-processes/)

- [ ] 10.1 Poisson process; inter-arrival time (varışlar arası süre) exponential dağılır; shot noise [H 28 Kas] [P Bl.10]
- [ ] 10.2 Random walk (rastgele yürüyüş) ve "uçurum kenarındaki maymun" problemi [H 28 Kas]
- [ ] 10.3 Random walk'tan Wiener process'e geçiş: s → 0, T → 0, s²/T = α [H 28 Kas, H tahta]
- [ ] 10.4 Wiener process: R = α·min(t₁, t₂); everywhere continuous, nowhere differentiable [H 5 Ara]
- [ ] 10.5 Brownian motion problemleri: independent increments ile çözüm ve conditional distribution [H 12 Ara]
- [ ] 10.6 Physical Brownian motion: Langevin equation ve Ornstein–Uhlenbeck process; hocanın "türevlenebilir Brownian motion" dediği şey [H 28 Kas] [+]
- [ ] 10.7 Markov chains (Markov zincirleri): transition matrix (geçiş matrisi), Chapman–Kolmogorov, stationary distribution (durağan dağılım); syllabus'ta var, derste neredeyse işlenmedi [P Bl.15] [+]
- [ ] 10.8 Markov processes ve queueing theory (kuyruk teorisi), örneğin M/M/∞ [H 5 Ara] [P Bl.16]
- [ ] 10.9 MCMC ve Metropolis–Hastings [H 7 Kas] [+]
- [ ] 10.10 Martingale [+]

### [Modül 11 — Stochastic calculus (stokastik hesap): Itô](11-stochastic-calculus/)

- [ ] 11.1 Mean-square continuity, derivative ve integral (ortalama-kare anlamında süreklilik, türev, integral) [P Bl.9]
- [ ] 11.2 Ordinary calculus neden çöker: (dW)² = dt ve Itô table (Itô tablosu) [H 19 Ara, H tahta]
- [ ] 11.3 Itô integral: ∫W dW = W²/2 − t/2; Itô isometry (Itô izometrisi) [H 26 Ara]
- [ ] 11.4 Itô's lemma [H 19 Ara, 26 Ara]
- [ ] 11.5 SDE (stochastic differential equation, stokastik diferansiyel denklem): drift ve diffusion terimleri; Euler–Maruyama simulation [H 19 Ara] [+]
- [ ] 11.6 Geometric Brownian motion ve Black–Scholes [H 28 Kas, 19 Ara, 26 Ara]
- [ ] 11.7 Hermite polynomials (Hermite polinomları) [H 26 Ara]
- [ ] 11.8 Fokker–Planck equation: SDE'den density'nin PDE'sine; heat equation (ısı denklemi) [H 12 Ara, H tahta] [+]
- [ ] 11.9 Schwartz distributions (genelleştirilmiş fonksiyonlar) ve δ [H 19 Ara, H tahta]
- [ ] 11.10 Itô ve Stratonovich farkı [+]

### [Modül 12 — Filtering ve chaos (filtreleme ve kaos)](12-filtering-and-chaos/)

- [ ] 12.1 Wiener filter [Hk] [+]
- [ ] 12.2 LMS ve RLS [H 21 Kas, H tahta] [Hk]
- [ ] 12.3 Kalman filter = recursive Bayes (tekrarlı Bayes): innovation, Kalman gain (kazanç), error covariance P [H 17 Eki, H tahta]
- [ ] 12.4 EKF, UKF, adaptive ve SVD-based Kalman [H tahta]
- [ ] 12.5 Residual analysis (artık analizi): noise mu, chaos mu? [H 19 Ara, H tahta]
- [ ] 12.6 Chaos: Poincaré, Lorenz attractor, Lyapunov exponent, turbulence (türbülans) [H 3 Eki, 19 Ara]

### [Modül 13 — Optimization (optimizasyon): öğrenmenin matematiği](13-optimization/)

- [ ] 13.1 Gradient descent ve SGD (stochastic gradient descent); mini-batch gradient bir sample mean'dir (örneklem ortalaması) [+]
- [ ] 13.2 SGD noise ve Langevin dynamics: SDE ile sampling; Modül 11 ile diffusion models arasındaki köprü [+]
- [ ] 13.3 Automatic differentiation (otomatik türev): dual numbers (a + bε, ε² = 0) forward mode'dur; backpropagation (geri yayılım) [H 3 Eki] [+]
- [ ] 13.4 Backpropagation'a alternatifler ve gradient-free learning (gradyansız öğrenme); hocanın Ninova'daki Stanford makalesi henüz elimizde değil [H 19 Ara, 26 Ara]

### [Modül 14 — From math to AI (matematikten yapay zekâya)](14-ai/)

- [ ] 14.1 Learning = probabilistic model fitting (olasılıksal model uydurma): maximum likelihood, cross-entropy, MSE ve E[Y|X] [+]
- [ ] 14.2 Bayesian networks ve probabilistic graphical models (olasılıksal grafik modeller) [H 17 Eki, 24 Eki]
- [ ] 14.3 Energy-based models (enerji tabanlı modeller): Boltzmann machine, RBM, Hopfield network [H 21 Kas, 5 Ara]
- [ ] 14.4 VAE (variational autoencoder): reparameterization trick, ELBO, KL [H 24 Eki] [+]
- [ ] 14.5 Diffusion models: forward noising process, reverse SDE, score function (DDPM) [H 19 Ara, H tahta]
- [ ] 14.6 Autoregressive language models (otoregresif dil modelleri): next-token distribution, sampling, attention [+]
- [ ] 14.7 Graph neural networks (graf sinir ağları): graph Laplacian, graf üzerinde diffusion [+]
- [ ] 14.8 Category theory'ye kısa giriş; sheaf neural networks ve topological deep learning (hocanın araştırma alanı) [H 3 Eki, 5 Ara, 19 Ara]
- [ ] 14.9 PINN (physics-informed neural networks) ve Fourier Neural Operator [H 16 Eki 2026 ekranı]
- [ ] 14.10 Uncertainty quantification (belirsizlik ölçümü), outliers ve quantization [H 3 Eki, 14 Kas]
