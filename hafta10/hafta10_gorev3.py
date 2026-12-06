# Görev 3 - Arama yarışması
# Halil İbrahim Arslan 20253004034

import random


def lineer_ara(liste, hedef):
    adim = 0
    for i in range(len(liste)):
        adim += 1
        if liste[i] == hedef:
            return i, adim
    return -1, adim


def ikili_ara(liste, hedef):
    sol = 0
    sag = len(liste) - 1
    adim = 0
    while sol <= sag:
        adim += 1
        orta = (sol + sag) // 2
        if liste[orta] == hedef:
            return orta, adim
        elif liste[orta] < hedef:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1, adim


random.seed(2026)
sayilar = sorted(random.sample(range(1, 1_000_001), 100_000))

dogrusal_toplam = 0
ikili_toplam = 0

for indeks in range(0, 100_000, 5000):
    hedef = sayilar[indeks]
    _, adim_d = lineer_ara(sayilar, hedef)
    _, adim_i = ikili_ara(sayilar, hedef)
    dogrusal_toplam += adim_d
    ikili_toplam += adim_i

dogrusal_ort = dogrusal_toplam / 20
ikili_ort = ikili_toplam / 20

_, yok_d = lineer_ara(sayilar, -5)
_, yok_i = ikili_ara(sayilar, -5)

print(f"Ortalama adım (20 arama) -> doğrusal: {dogrusal_ort:.1f}   ikili: {ikili_ort:.1f}")
print(f"Olmayan eleman (-5)      -> doğrusal: {yok_d}    ikili: {yok_i}")
print("Yorum: İkili arama her adımda arama aralığını yarıya indirdiği için doğrusal aramaya göre çok daha az adımda sonuca ulaşır.")
