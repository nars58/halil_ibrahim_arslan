# Görev 1 - Not istatistiği
# Halil İbrahim Arslan 20253004034


def ortalama(notlar):
    return sum(notlar) / len(notlar)


def medyan(notlar):
    kopya = notlar[:]
    kopya.sort()
    n = len(kopya)
    if n % 2 == 1:
        return kopya[n // 2]
    return (kopya[n // 2 - 1] + kopya[n // 2]) / 2


def mod(notlar):
    en_cok_sayi = notlar[0]
    en_cok_adet = notlar.count(en_cok_sayi)
    for puan in notlar:
        adet = notlar.count(puan)
        if adet > en_cok_adet:
            en_cok_adet = adet
            en_cok_sayi = puan
    return en_cok_sayi


def aralik(notlar):
    return max(notlar) - min(notlar)


notlar = [int(t) for t in input("Notlar: ").split()]

ort = ortalama(notlar)
med = medyan(notlar)
mod_degeri = mod(notlar)
aralik_degeri = aralik(notlar)
ustundekiler = [puan for puan in notlar if puan > ort]

print(f"n={len(notlar)}  ortalama={ort:.2f}  medyan={med}  mod={mod_degeri}  aralık={aralik_degeri}")
print(f"Ortalamanın üstü: {ustundekiler}")
