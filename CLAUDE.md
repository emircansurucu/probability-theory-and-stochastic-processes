# Bu reponun yazım kuralları

Bu repo, Emircan'ın İTÜ KOM505E (Probability Theory and Stochastic Processes, Prof. Dr. Mustafa Doğan) dersi üzerine kurduğu kişisel çalışma reposudur. Amaç sınav değil, yapay zekânın matematiğini tartışabilecek düzeyde öğrenmek. Bu repoda çalışan her oturum aşağıdaki kurallara uyar.

## Dil

- Anlatım Türkçe.
- Teknik terimler İngilizce yazılır; her dosyada bir terim ilk geçtiğinde parantez içinde Türkçesi verilir: "random variable (rastgele değişken)". Sonraki geçişlerde yalnız İngilizcesi kullanılır, Türkçe ekler kesme işaretiyle eklenir: "random variable'ın".

## Yapı

- Üç seviye: modül klasörü → başlık klasörü → alt başlık dosyası. Dördüncü seviye yok; büyüyen bir alt başlık ikiye bölünür.
- Klasör ve dosya adları İngilizce ve ASCII: `07-information-theory/7.2-shannon-entropy/7.2.1-surprise.md`.
- Başlık klasörleri konu işlendikçe açılır; boş klasör açılmaz.
- Her modül klasöründe ve her başlık klasöründe bir `README.md` vardır: modülün/başlığın kısa açıklaması ve altındakilerin listesi.
- Görseller başlık klasöründeki `figures/` altında durur. Onları üreten Python kodu `code/<modül-klasörü>/` altında durur ve repo kökünden çalıştırılır.
- Ana `README.md` tüm programı tutar. Bir başlığın bütün alt başlıkları bitince oradaki kutucuk işaretlenir (`- [x]`) ve başlığa link verilir.

## Alt başlık şablonu

Her alt başlık şu sırayla ilerler (başlıklar `##` ile):

1. **Soru** — kavramın cevap verdiği soru; neden gerektiği.
2. **Sezgi** — günlük hayattan ya da mühendislikten (sensör, lidar, IMU, uçuş kontrolü, tracker) bir örnek.
3. **Elle küçük bir hesap** — formülden önce sayılarla.
4. **Tanım ve formül** — her sembol ilk kullanıldığında açıklanır.
5. **Türetme** — satır satır, her adımın gerekçesiyle; "açıktır ki" yok.
6. **Görsel** — gerekiyorsa; sabit PNG veya GIF.
7. **Kodla doğrulama** — kısa Python bloğu; tam kod `code/` altında.
8. **Olasılıkta ve yapay zekâda nerede çıkar.**
9. **Hocanın notlarında** — hangi tarihli notta, hangi örnekle geçtiği; nottaki hatalar varsa belirtilir.
10. **Tartışma noktası** — bir karşı örnek, yaygın bir yanılgı ya da bir itiraz.
11. **Sorular** — kavram sorusu, hesap sorusu, tartışma sorusu. Çözümler `<details><summary>Çözümü göster</summary> ... </details>` içinde.
12. **Özet** ve bir sonraki alt başlığa link.

Bir bölüm o konuda gerçekten bir şey katmıyorsa atlanabilir.

## Anlatım tarzı

- Paragraf ağırlıklı yazılır. Madde işareti yalnızca gerçekten paralel öğeler olduğunda kullanılır.
- Kısa, somut cümleler; sayılar, örnekler, birimler.
- Hocanın kısa notlarının arası doldurulur; hoca hata yaptıysa nazikçe doğrusu verilir.

## Matematik

- Satır içi: `$...$`. Ayrı satırda duran denklemler ```` ```math ```` bloklarında.
- Tablo hücrelerinde LaTeX kullanılmaz (GitHub'da bozulabiliyor); orada düz metin ve Unicode (σ, μ, ≤, ∫) kullanılır.
- Her sayısal sonuç kodla doğrulanır.

## Görseller

- Renkler: gerçek fonksiyon/ana seri koyu gri `#191919`; karşılaştırılan seriler sırasıyla `#257de0`, `#f47230`, `#00b894`, `#f2a600`. Izgara açık gri, eksen yazıları `#666666`.
- Grafik başlığı bulguyu söyler; birden fazla seride legend vardır.
- Etkileşimli görseller sohbette kullanılır; repoya sabit PNG ya da GIF girer.

## Etiketler

`[H 10 Eki]` hocanın o tarihli notu · `[H tahta]` 2026 tahta fotoğrafı · `[H MGF]`, `[H MV]`, `[H slayt]`, `[H Ek-1]`, `[H Ek-2]` hocanın ek notları · `P` Papoulis & Pillai · `KY` Kayran & Yücel · `F` Freund · `Hy` Hayes · `Hk` Haykin · `[+]` eklenen konu.

## Git

- Her alt başlık, kullanıcı içeriği onayladıktan sonra tek bir commit olarak `main`'e gönderilir.
- Commit mesajı Türkçe ve konuyu söyler: `0.1.1 Taylor series fikri`.
