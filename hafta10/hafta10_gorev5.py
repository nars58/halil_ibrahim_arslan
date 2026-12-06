# Görev 5 - Sayısal Loto simülasyonu
# Halil İbrahim Arslan 20253004034

import math
import random


def kupon():
    sayilar = []
    while len(sayilar) < 6:
        sayi = random.randint(1, 49)
        if sayi not in sayilar:
            sayilar.append(sayi)
    sayilar.sort()
    return sayilar


def isabet_sayisi(benim_kuponum, cekilis):
    tutan = 0
    for sayi in benim_kuponum:
        if sayi in cekilis:
            tutan += 1
    return tutan


def teorik_beklenen(k, cekilis_sayisi):
    olasilik = (math.comb(6, k) * math.comb(43, 6 - k)) / math.comb(49, 6)
    return olasilik * cekilis_sayisi


benim_kuponum = kupon()
cekilis_sayisi = 10000
sayac = [0] * 7

for _ in range(cekilis_sayisi):
    cekilis = kupon()
    tutan = isabet_sayisi(benim_kuponum, cekilis)
    sayac[tutan] += 1

print("Kuponum:", benim_kuponum)
print(f"{'İsabet':<10}{'Deneysel':<12}{'Teorik (Beklenen)'}")
for k in range(7):
    beklenen = teorik_beklenen(k, cekilis_sayisi)
    print(f"{k:<10}{sayac[k]:<12}{beklenen:.1f}")
