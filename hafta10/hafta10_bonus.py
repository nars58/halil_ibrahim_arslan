# Bonus - Eratosten kalburu
# Halil İbrahim Arslan 20253004034


def eratosten(sinir):
    asal_mi = [True] * (sinir + 1)
    asal_mi[0] = False
    asal_mi[1] = False

    sayi = 2
    while sayi * sayi <= sinir:
        if asal_mi[sayi]:
            for kat in range(sayi * sayi, sinir + 1, sayi):
                asal_mi[kat] = False
        sayi += 1

    return [i for i in range(2, sinir + 1) if asal_mi[i]]


asallar = eratosten(100)
print("Asal sayılar:", asallar)
print("Toplam asal sayısı:", len(asallar))
