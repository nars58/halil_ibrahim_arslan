# Görev 5 - Hayat Oyunu
# Halil İbrahim Arslan 20253004034


def tahta_olustur(satir_sayisi, sutun_sayisi):
    return [[0] * sutun_sayisi for _ in range(satir_sayisi)]


def komsu_say(t, i, j):
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    toplam = 0
    for di in range(-1, 2):
        for dj in range(-1, 2):
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < satir_sayisi and 0 <= nj < sutun_sayisi:
                toplam += t[ni][nj]
    return toplam


def sonraki_nesil(t):
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    yeni = [[0] * sutun_sayisi for _ in range(satir_sayisi)]

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            komsu = komsu_say(t, i, j)
            if t[i][j] == 1:
                if komsu == 2 or komsu == 3:
                    yeni[i][j] = 1
            else:
                if komsu == 3:
                    yeni[i][j] = 1
    return yeni


def tahta_yazdir(t):
    for i in range(len(t)):
        satir = ""
        for j in range(len(t[i])):
            if t[i][j] == 1:
                satir += "■ "
            else:
                satir += "· "
        print(satir)


def canli_konumlar(t):
    konumlar = []
    for i in range(len(t)):
        for j in range(len(t[i])):
            if t[i][j] == 1:
                konumlar.append((i, j))
    return konumlar


def konum_metni(konumlar):
    metin = ""
    for satir, sutun in konumlar:
        metin += f"({satir},{sutun}) "
    return metin.strip()


tahta = tahta_olustur(8, 8)
tahta[0][1] = 1
tahta[1][2] = 1
tahta[2][0] = 1
tahta[2][1] = 1
tahta[2][2] = 1

print("Başlangıç canlılar:", konum_metni(canli_konumlar(tahta)))
tahta_yazdir(tahta)

for _ in range(4):
    tahta = sonraki_nesil(tahta)

print("\n4 nesil sonra:     ", konum_metni(canli_konumlar(tahta)))
tahta_yazdir(tahta)
