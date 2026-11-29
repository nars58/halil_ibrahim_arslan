# Görev 5 - Hedefi Vur oyunu
# Halil İbrahim Arslan 20253004034

import math
import random
import tkinter as tk
from tkinter import messagebox


class Oyun:
    def __init__(self, genislik=360, yukseklik=220, yaricap=18):
        self.genislik = genislik
        self.yukseklik = yukseklik
        self.yaricap = yaricap
        self.puan = 0
        self.kalan_sure = 30
        self.hedef_x = 0
        self.hedef_y = 0
        self.hedef_tasi()

    def hedef_tasi(self):
        self.hedef_x = random.randint(self.yaricap + 5, self.genislik - self.yaricap - 5)
        self.hedef_y = random.randint(self.yaricap + 5, self.yukseklik - self.yaricap - 5)

    def isabet_mi(self, x, y):
        uzaklik = math.hypot(x - self.hedef_x, y - self.hedef_y)
        return uzaklik <= self.yaricap


class HedefiVurPenceresi:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Hedefi Vur")
        self.oyun = Oyun()

        self.bilgi_degiskeni = tk.StringVar()
        self.bilgi_guncelle()

        self.etiket = tk.Label(self.p, textvariable=self.bilgi_degiskeni)
        self.etiket.pack(pady=5)

        self.tuval = tk.Canvas(self.p, width=self.oyun.genislik, height=self.oyun.yukseklik, bg="white")
        self.tuval.pack(padx=8, pady=5)

        self.hedef_ciz()
        self.tuval.bind("<Button-1>", self.tikla)
        self.p.after(1000, self.saniye_ilerle)

    def bilgi_guncelle(self):
        self.bilgi_degiskeni.set(f"Puan: {self.oyun.puan}  Süre: {self.oyun.kalan_sure} sn")

    def hedef_ciz(self):
        self.tuval.delete("all")
        x = self.oyun.hedef_x
        y = self.oyun.hedef_y
        r = self.oyun.yaricap
        self.tuval.create_oval(x - r, y - r, x + r, y + r, fill="orange", outline="black")

    def tikla(self, olay):
        if self.oyun.kalan_sure <= 0:
            return
        if self.oyun.isabet_mi(olay.x, olay.y):
            self.oyun.puan += 1
            self.oyun.hedef_tasi()
            self.hedef_ciz()
            self.bilgi_guncelle()

    def saniye_ilerle(self):
        self.oyun.kalan_sure -= 1
        if self.oyun.kalan_sure > 0:
            self.oyun.hedef_tasi()
            self.hedef_ciz()
            self.bilgi_guncelle()
            self.p.after(1000, self.saniye_ilerle)
        else:
            self.bilgi_guncelle()
            messagebox.showinfo("Oyun Bitti", f"Süre doldu! Toplam puanınız: {self.oyun.puan}")


if __name__ == "__main__":
    uygulama = HedefiVurPenceresi()
    uygulama.p.mainloop()
