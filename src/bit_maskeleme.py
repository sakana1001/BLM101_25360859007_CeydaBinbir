# cihaz özellikleri-----------------------------------------------
 
ozellikler = ["Mobil Veri",
              "Wifi",
              "Bluetooth",
              "Kamera",
              "Mikrofon",
              "Uçak Modu",
              "Enerji Tasarrufu",
              "GPS"]

durum = 0b00000000  # tüm özelliklerin durumu tek bir 8-bitlik sayıda tutulur, başlangıçta hepsi kapalı

# 8 bit olarak durumlarının yazılması----------------------------------------------------
def sekizBit():
    return format(durum, '08b')  # sayıyı 8 haneli ikilik metne çevirir

#fonksiyonlar-----------------------------------------

def tablo():    #tabloyu yazdıran fonksiyon
    print("\n\n")
    print(f"{'Donanım':<18} |  {'Durum':<10}")
    print("-" * 28)

    for i, isim in enumerate(ozellikler):
       deger = (durum >> i) & 1  # i. biti en sağa kaydırıp sadece onu alır
       durumYazi = "Açık" if deger == 1 else "Kapalı"
       print(f"{isim:<18} |  {durumYazi:<10}")

def durumlariGor(): #açık donanımları ve ikilik halini yazdıran fonksiyon

    tablo()
    print("\n")
    print(f"Sekiz Bitlik Hali: {sekizBit()}")
    print("\n")
    print(f"Açık Donanımlar:",end=" ")
    for i, isim in enumerate(ozellikler):
        if (durum >> i) & 1 == 1:
            print(isim,end=", ")

def ozelligiAc(): # cihaz ozelliğini acan fonksiyon-----------------------------------------------------
    global durum  # fonksiyon dışındaki durum değişkenini değiştirebilmek için
    print("\n\n")
    print("Açmak istediğiniz özelliği seçiniz:")
    i=1
    for isim in ozellikler: #özellikleri başlarında sayılarla yazdırır
        print(f"{i}-{isim}")
        i=i+1
    print("Seçiminiz:")
    sayi=int(input())- 1 #girilen özelliğin bit numarası

    if sayi < 0 or sayi > 7:   # 1-8 dışındaki girişleri engeller
        print("Geçersiz seçim, 1-8 arası bir sayı giriniz.")
        return

    durum |= (1 << sayi)  #or ile sadece o biti 1 yapan işlem
    tablo()
    print(f"\n{ozellikler[sayi]} açıldı. Sekiz Bitlik Hali: {sekizBit()}")

def ozelligiKapat(): #cihaz özelliğini kapatan fonksiyon-------------------------------------------------
    global durum
    print("\n")
    print("Kapatmak istediğiniz özelliği seçiniz:")
    i=1
    for isim in ozellikler:
        print(f"{i}-{isim}")
        i=i+1

    sayi=int(input("Seçiminiz:"))- 1 #girilen özelliğin bit numarası

    if sayi < 0 or sayi > 7:
        print("Geçersiz seçim, 1-8 arası bir sayı giriniz.")
        return

    durum &= ~(1 << sayi) #and ve not ile sadece o biti 0 yapar
    tablo()
    print(f"\n{ozellikler[sayi]} kapatıldı.\nSekiz Bitlik Hali: {sekizBit()}")

def tersineCevir():#cihaz özelliğini tersine çeviren fonksiyon----------------------------------------
    global durum
    print("\n")
    print("Tersine Çevirmek istediğiniz özelliği seçiniz:")
    i=1
    for isim in ozellikler:
        print(f"{i}-{isim}")
        i=i+1

    sayi=int(input("Seçiminiz:"))- 1 #girilen özelliğin bit numarası

    if sayi < 0 or sayi > 7:
        print("Geçersiz seçim, 1-8 arası bir sayı giriniz.")
        return

    durum ^= (1 << sayi) # xor ile sadece o bit tersine çevrilir
    tablo()
    print(f"\n{ozellikler[sayi]} tersine çevrildi.\nSekiz Bitlik Hali: {sekizBit()}")

#menu------------------------------------------------------------------------------------------------
while True:#menunun sürekli ekranda kalmasını sağlar
    print("\n\n-------SANAL DONANIM DURUM PANELİ--------")
    print("Lütfen yapmak istediğiniz işlemi seçiniz:\n1- Durumları Gör\n2- Bir Özelliği Aç\n3- Bir Özelliği Kapa\n4- Bir Özelliği Tersine Çevir\n5- Çıkış")
    print("Seçiminiz:")
    sayi = int(input())
    if sayi==1:
        durumlariGor()
    elif sayi==2:
        ozelligiAc()
    elif sayi==3:
        ozelligiKapat()
    elif sayi==4:
        tersineCevir()
    elif sayi==5:
        break
    else :
        print("Geçersiz sayı, lütfen geçerli sayı giriniz.")