# Görev 4 - Kabarcık sıralaması
# Halil İbrahim Arslan 20253004034


def kabarcik_sirala(liste):
    n = len(liste)
    karsilastirma = 0
    takas = 0
    for i in range(n - 1):
        takas_oldu = False
        for j in range(n - 1 - i):
            karsilastirma += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                takas_oldu = True
        if not takas_oldu:
            break
    return karsilastirma, takas


def secmeli_sirala(liste):
    n = len(liste)
    karsilastirma = 0
    takas = 0
    for i in range(n - 1):
        en_kucuk = i
        for j in range(i + 1, n):
            karsilastirma += 1
            if liste[j] < liste[en_kucuk]:
                en_kucuk = j
        if en_kucuk != i:
            liste[i], liste[en_kucuk] = liste[en_kucuk], liste[i]
            takas += 1
    return karsilastirma, takas


listeler = [
    [5, 2, 9, 1, 7, 3],
    [1, 2, 3, 4, 5, 6],
    [6, 5, 4, 3, 2, 1]
]

print(f"{'Liste':<22}{'Kabarcık (karş., takas)':<26}{'Seçmeli (karş., takas)'}")
for orijinal in listeler:
    kopya1 = orijinal[:]
    kopya2 = orijinal[:]
    sonuc_k = kabarcik_sirala(kopya1)
    sonuc_s = secmeli_sirala(kopya2)
    print(f"{str(orijinal):<22}{str(sonuc_k):<26}{str(sonuc_s)}")
