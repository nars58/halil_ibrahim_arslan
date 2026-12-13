# Görev 3 - Sihirli kare
# Halil İbrahim Arslan 20253004034


def sihirli_mi(m):
    n = len(m)
    if n == 0:
        return False
    for satir in m:
        if len(satir) != n:
            return False

    goruldu = [False] * (n * n + 1)
    for i in range(n):
        for j in range(n):
            deger = m[i][j]
            if deger < 1 or deger > n * n or goruldu[deger]:
                return False
            goruldu[deger] = True

    sihirli_sabit = n * (n * n + 1) // 2

    for i in range(n):
        satir_toplam = 0
        sutun_toplam = 0
        for j in range(n):
            satir_toplam += m[i][j]
            sutun_toplam += m[j][i]
        if satir_toplam != sihirli_sabit or sutun_toplam != sihirli_sabit:
            return False

    ana_kosegen = 0
    ters_kosegen = 0
    for i in range(n):
        ana_kosegen += m[i][i]
        ters_kosegen += m[i][n - 1 - i]

    if ana_kosegen != sihirli_sabit or ters_kosegen != sihirli_sabit:
        return False

    return True


def siyam(n):
    if n < 1 or n % 2 == 0:
        return None
    kare = [[0] * n for _ in range(n)]
    satir = 0
    sutun = n // 2

    for sayi in range(1, n * n + 1):
        kare[satir][sutun] = sayi
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun + 1) % n
        if kare[yeni_satir][yeni_sutun] != 0:
            satir = (satir + 1) % n
        else:
            satir = yeni_satir
            sutun = yeni_sutun

    return kare


def yazdir(m):
    for satir in m:
        satir_metni = ""
        for deger in satir:
            satir_metni += f"{deger:3}"
        print(satir_metni)


ornek = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
print(f"sihirli_mi({ornek}) -> {sihirli_mi(ornek)}")

kare5 = siyam(5)
yazdir(kare5)
print(f"sihirli_mi(siyam(5)) -> {sihirli_mi(kare5)}")
