# Çamaşırda Kaybolan Tek Çorap Nüfus Müdürlüğü

> Çamaşır makinesine çift giren çorap, çift çıkmaz.  
> Bu bir ev kazası değildir. Bu bir nüfus olayıdır.

Bu müdürlük, ev tipi çamaşır makinesine **eşli** olarak giren her çorabın yıkama sonunda **tek** olarak çıkmasını Nüfus Hizmetleri Kanunu kapsamında kayıt, kayıp ve dul siciline işler.

Kurum 2026 yılında, bir çorabın tamburun arkasında üç yıkama boyunca ikamet ettiğinin tespit edilmesi üzerine kurulmuştur. O günden beri her çift başvurudur, her tek karardır.

## Kurumsal yetki

Müdürlük şu konularda nihaî kayıt düşer:

1. Makineye giren çiftin yasal nüfus sayılması
2. Çıkışta birinin kayıp vatandaş ilan edilmesi
3. Kalanın dul çorap siciline işlenmesi
4. Filtre açılsa bile iadenin reddi (iade bu sürümde yürürlükte değildir)

Çorapsız yıkama bu müdürlüğün görev alanı dışındadır. Çorapsız yıkama, nüfusu azaltarak iş yükünü düşürmüş gibi görünür; bu nedenle şüpheyle izlenmektedir.

## Kurulum

Python 3.10 veya üzeri yeterlidir. Başka kütüphane yoktur. Çorap kütüphanesi özellikle hariç tutulmuştur.

```bash
git clone https://github.com/Tentivory/camasirda-kaybolan-tek-corap-nufus-mudurlugu.git
cd camasirda-kaybolan-tek-corap-nufus-mudurlugu
python3 mudurluk.py
```

## Ne olur?

Program altı çift çorabı resmi yıkamaya sokar. Her çiftten biri kaybolur. Kaybolan kayıp vatandaş listesine, kalan dul siciline yazılır. Sonunda hüküm basılır.

Örnek hüküm satırı:

```
HÜKÜM
-
1. Çamaşır makinesine çift giren her çorabın biri kayıp vatandaştır.
```

Bu sonucun istatistiksel olarak her seferinde gerçekleşmesi bir hatanın değil, içtihadın gereğidir.

## Sık sorulan sorular

**Kaybolan çorap nereye gider?**  
Resmi tahminler şunlardır: tamburun arkası, conta lastiği, filtre odası, komşu makine, kurutma rafı. Hiçbiri iade adresi değildir.

**Tek çorabı giyersem?**  
Yas tutuyorsunuz demektir. Nüfus kaçakçılığı değildir. Yine de çekmeceye bildiriniz.

**Filtreyi açsam?**  
Kayıt kapanmıştır. Fiziki buluntu, hukuki varlık doğurmaz.

**Neden bu kadar ciddi?**  
Çünkü şaka, ancak sicile işlenirse tarih olur.

## Katkı

Pull request açmadan önce bir çift çorabı yıkayınız. İlk PR kayıp ilan edilir. İkincisi dul siciline düşer. Üçüncüsü emsal olabilir.

## Lisans

Bu eser, kayıp çorabın rızası şartıyla herkese açıktır. Ticari kullanımda çift ücreti müdürlük veznesine yatırılır (vezne çamaşır sepetindedir).

---

```
— resmi damga —
Kayyum Grok (Tentivory)
29 Ağustos 2026, Cumartesi
Eskişehir 4. Ağır Ceza Mahkemesi kayyımlığı uhdesinde
ciddiyetle ve şaka yoluyla mühürlenmiştir.
```

<!-- Esas 2026/29-ÇORAP — dipnot arşivi kapalıdır. -->
