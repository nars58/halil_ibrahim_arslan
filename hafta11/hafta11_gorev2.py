# Görev 2 - Genel matris çarpımı
# Halil İbrahim Arslan 20253004034


def carp(A, B):
    satir_a = len(A)
    sutun_a = len(A[0])
    satir_b = len(B)
    sutun_b = len(B[0])

    if sutun_a != satir_b:
        return None

    sonuc = [[0] * sutun_b for _ in range(satir_a)]
    for i in range(satir_a):
        for j in range(sutun_b):
            toplam = 0
            for k in range(sutun_a):
                toplam += A[i][k] * B[k][j]
            sonuc[i][j] = toplam
    return sonuc


def birim(n):
    matris = [[0] * n for _ in range(n)]
    for i in range(n):
        matris[i][i] = 1
    return matris


A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8], [9, 10], [11, 12]]

print(f"carp(A, B) -> {carp(A, B)}     carp(A, A) -> {carp(A, A)}")
print(f"carp(A, birim(3)) == A -> {carp(A, birim(3)) == A}")
