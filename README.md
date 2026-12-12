# Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

**Ders:** BLM101 Bilgisayar Mühendisliğine Giriş
**Proje:** 3. Proje – Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)
**Öğrenci:** Ceyda Binbir
**Öğrenci No:** 25360859007

## Proje Ne Yapıyor?

Program bir telefonun 8 özelliğinin açık ya da kapalı olduğunu **tek bir 8-bitlik sayının** içinde tutar. Sayının her biti bir özelliği temsil eder: bit `1` ise özellik açık, `0` ise kapalıdır.

- **Bit 0:** Mobil Veri
- **Bit 1:** Wifi
- **Bit 2:** Bluetooth
- **Bit 3:** Kamera
- **Bit 4:** Mikrofon
- **Bit 5:** Uçak Modu
- **Bit 6:** Enerji Tasarrufu
- **Bit 7:** GPS

Program başladığında bütün özellikler kapalıdır, yani durum `00000000` olur.

Bu yapı, işlemcinin içindeki **durum yazmacının (status register)** bir benzetimidir. Gerçek işlemcilerde de tek bir baytın her biti ayrı bir bilgiyi, yani bir **bayrağı** taşır.

## Nasıl Çalıştırılır?

Python 3.6 veya daha yeni bir sürüm yeterlidir, ek bir kütüphane gerekmez. Kod `src` klasörünün içindedir:

```bash
cd src
python bit_maskeleme.py
```

Program açıldığında bir menü gelir:

1. Durumları Gör
2. Bir Özelliği Aç
3. Bir Özelliği Kapat
4. Bir Özelliği Tersine Çevir
5. Çıkış

Özellik seçerken 1 ile 8 arasında bir sayı girilir.

## Nasıl Çalışıyor?

Sayının içindeki tek bir bite dokunabilmek için önce o bitin **maskesi** oluşturulur. Maske, sadece istenen biti 1 olan bir sayıdır ve 1 sayısının sola kaydırılmasıyla elde edilir. Örneğin Kamera bit 3'te olduğu için maskesi `1 << 3`, yani `00001000` olur. Daha sonra bu maske ile durum arasında bir bit işlemi yapılır. Maskede 0 olan bitler değişmez, sadece seçilen bit etkilenir.

- **Açmak için OR kullanılır:** `durum |= (1 << sayi)`. OR, maskede 1 olan biti 1 yapar ve diğer bitlere dokunmaz.
- **Kapatmak için NOT ve AND kullanılır:** `durum &= ~(1 << sayi)`. NOT maskeyi tersine çevirir, AND sadece seçilen biti 0 yapar.
- **Tersine çevirmek için XOR kullanılır:** `durum ^= (1 << sayi)`. Bit 1 ise 0, 0 ise 1 olur.
- **Okumak için kaydırma ve AND kullanılır:** `(durum >> i) & 1`. Bit en sağa kaydırılır ve sadece o bit alınır.

**Örnek:** Program `00000000` ile başlar. Kamera açılınca durum `00001000`, ardından Wifi açılınca `00001010` olur. Uçak Modu tersine çevrilince `00101010`, son olarak Wifi kapatılınca `00101000` olur.

## Kodun Yapısı

Kod birkaç küçük fonksiyondan oluşur:

- `sekizBit()` durumu 8 haneli ikilik metne çevirir.
- `tablo()` her özelliği açık ya da kapalı olarak listeler.
- `durumlariGor()` tabloya ek olarak 8-bitlik hali ve açık olan donanımları gösterir.
- `ozelligiAc()`, `ozelligiKapat()` ve `tersineCevir()` kullanıcının seçtiği özelliğin bitini değiştirir.
- Programın sonundaki `while True` döngüsü menüyü ekranda tutar ve kullanıcı çıkışı seçene kadar devam eder.

Durumu değiştiren fonksiyonlarda `global durum` satırı kullanılır, çünkü fonksiyonun dışarıda tanımlanmış değişkeni güncelleyebilmesi gerekir. Ayrıca kullanıcı 1 ile 8 dışında bir sayı girerse program bunu bir `if` kontrolüyle engeller ve uyarı verir.
