# Görev 4 - Sinema salonu
# Halil İbrahim Arslan 20253004034

SIRALAR = "ABCDE"


def salon_olustur(satir_sayisi, sutun_sayisi):
    return [["."] * sutun_sayisi for _ in range(satir_sayisi)]


def kod_coz(kod, satir_sayisi=5, sutun_sayisi=8):
    kod = kod.strip().upper()
    if len(kod) < 2:
        return None
    satir = SIRALAR.find(kod[0])
    if satir == -1 or satir >= satir_sayisi:
        return None
    numara = kod[1:]
    if not numara.isdigit():
        return None
    sutun = int(numara) - 1
    if sutun < 0 or sutun >= sutun_sayisi:
        return None
    return [satir, sutun]


def koltuk_ayir(salon, kod):
    konum = kod_coz(kod, len(salon), len(salon[0]))
    if konum is None:
        return "Geçersiz koltuk"
    satir = konum[0]
    sutun = konum[1]
    duzgun_kod = kod.strip().upper()
    if salon[satir][sutun] == "X":
        return f"{duzgun_kod} dolu"
    salon[satir][sutun] = "X"
    return f"{duzgun_kod} ayrıldı"


def koltuk_iptal(salon, kod):
    konum = kod_coz(kod, len(salon), len(salon[0]))
    if konum is None:
        return "Geçersiz koltuk"
    satir = konum[0]
    sutun = konum[1]
    duzgun_kod = kod.strip().upper()
    if salon[satir][sutun] == ".":
        return f"{duzgun_kod} zaten boş"
    salon[satir][sutun] = "."
    return f"{duzgun_kod} iptal edildi"


def salon_yazdir(salon):
    sutun_sayisi = len(salon[0])
    baslik = "  "
    for j in range(1, sutun_sayisi + 1):
        baslik += f"{j} "
    print(baslik)
    for i in range(len(salon)):
        satir_metni = f"{SIRALAR[i]} "
        for j in range(sutun_sayisi):
            satir_metni += f"{salon[i][j]} "
        print(satir_metni)


def doluluk_orani(salon):
    satir_sayisi = len(salon)
    sutun_sayisi = len(salon[0])
    dolu = 0
    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            if salon[i][j] == "X":
                dolu += 1
    toplam = satir_sayisi * sutun_sayisi
    yuzde = (dolu / toplam) * 100
    return dolu, toplam, yuzde


def en_bos_sira(salon):
    en_cok_bos = -1
    en_bos_indeks = 0
    for i in range(len(salon)):
        bos_sayisi = 0
        for j in range(len(salon[i])):
            if salon[i][j] == ".":
                bos_sayisi += 1
        if bos_sayisi > en_cok_bos:
            en_cok_bos = bos_sayisi
            en_bos_indeks = i
    return SIRALAR[en_bos_indeks]


def main():
    salon = salon_olustur(5, 8)
    while True:
        print("\n1-Koltuk ayır  2-İptal  3-Salon planı  4-Doluluk  5-Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            kod = input("Koltuk kodu: ")
            print(koltuk_ayir(salon, kod))
        elif secim == "2":
            kod = input("Koltuk kodu: ")
            print(koltuk_iptal(salon, kod))
        elif secim == "3":
            salon_yazdir(salon)
        elif secim == "4":
            dolu, toplam, yuzde = doluluk_orani(salon)
            print(f"Doluluk: {dolu}/{toplam} = %{yuzde:.1f}   En boş sıra: {en_bos_sira(salon)}")
        elif secim == "5":
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
