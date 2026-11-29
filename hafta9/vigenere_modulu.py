# Vigenere Şifreleme Modülü - Görev 3
# Halil İbrahim Arslan 20253004034

BUYUK = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KUCUK = "abcdefghijklmnopqrstuvwxyz"


def vigenere(metin, anahtar, yon=1):
    anahtar = anahtar.upper()
    sonuc = ""
    j = 0
    for karakter in metin:
        kayma = BUYUK.find(anahtar[j % len(anahtar)])
        if karakter in BUYUK:
            sira = BUYUK.find(karakter)
            sonuc += BUYUK[(sira + yon * kayma) % 26]
            j += 1
        elif karakter in KUCUK:
            sira = KUCUK.find(karakter)
            sonuc += KUCUK[(sira + yon * kayma) % 26]
            j += 1
        else:
            sonuc += karakter
    return sonuc
