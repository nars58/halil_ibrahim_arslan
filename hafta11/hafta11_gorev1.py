# Görev 1 - Matris araçları
# Halil İbrahim Arslan 20253004034


def yazdir(m):
    for satir in m:
        satir_metni = ""
        for deger in satir:
            satir_metni += f"{deger:3}"
        print(satir_metni)


def satir_toplamlari(m):
    sonuc = []
    for i in range(len(m)):
        toplam = 0
        for j in range(len(m[i])):
            toplam += m[i][j]
        sonuc.append(toplam)
    return sonuc


def sutun_toplamlari(m):
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0])
    sonuc = []
    for j in range(sutun_sayisi):
        toplam = 0
        for i in range(satir_sayisi):
            toplam += m[i][j]
        sonuc.append(toplam)
    return sonuc


def en_buyuk(m):
    en_buyuk_deger = m[0][0]
    konumlar = []
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] > en_buyuk_deger:
                en_buyuk_deger = m[i][j]
                konumlar = [[i, j]]
            elif m[i][j] == en_buyuk_deger:
                konumlar.append([i, j])
    return en_buyuk_deger, konumlar


matris = [
    [3, 8, 1, 5],
    [7, 2, 9, 4],
    [4, 6, 5, 0]
]

yazdir(matris)
deger, konumlar = en_buyuk(matris)
print(f"Satırlar: {satir_toplamlari(matris)}  Sütunlar: {sutun_toplamlari(matris)}  En büyük: {deger} -> {konumlar}")
