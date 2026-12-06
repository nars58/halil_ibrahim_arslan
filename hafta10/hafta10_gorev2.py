# Görev 2 - Türkçe harf frekansı
# Halil İbrahim Arslan 20253004034

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def turkce_kucult(metin):
    return metin.replace("I", "ı").replace("İ", "i").lower()


def harf_frekansi(metin):
    kucuk_metin = turkce_kucult(metin)
    sayac = [0] * 29
    for karakter in kucuk_metin:
        indeks = ALFABE.find(karakter)
        if indeks != -1:
            sayac[indeks] += 1
    return sayac


def en_sik_harf(sayac):
    en_buyuk_indeks = 0
    for i in range(1, len(sayac)):
        if sayac[i] > sayac[en_buyuk_indeks]:
            en_buyuk_indeks = i
    return ALFABE[en_buyuk_indeks], sayac[en_buyuk_indeks]


metin = input("Metin: ")
sayac = harf_frekansi(metin)

for i in range(len(ALFABE)):
    if sayac[i] >= 3:
        yildizlar = "*" * sayac[i]
        print(f"{ALFABE[i]}: {yildizlar} {sayac[i]}")

toplam = sum(sayac)
harf, adet = en_sik_harf(sayac)
print(f"Toplam {toplam} harf · en sık: {harf} ({adet})")
