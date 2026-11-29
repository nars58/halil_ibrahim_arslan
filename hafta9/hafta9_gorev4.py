# Görev 4 - Çizim tahtası
# Halil İbrahim Arslan 20253004034

import tkinter as tk


class CizimTahtasi:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Çizim Tahtası")

        self.renk_degiskeni = tk.StringVar(value="black")
        self.kalinlik_degiskeni = tk.IntVar(value=3)
        self.sayac_degiskeni = tk.StringVar(value="0 çizgi")

        self.son_x = 0
        self.son_y = 0
        self.cizgi_sayisi = 0

        self.ust_cerceve = tk.Frame(self.p)
        self.ust_cerceve.pack(padx=5, pady=5)

        tk.Radiobutton(self.ust_cerceve, text="Siyah", variable=self.renk_degiskeni, value="black").pack(side="left", padx=4)
        tk.Radiobutton(self.ust_cerceve, text="Kırmızı", variable=self.renk_degiskeni, value="red").pack(side="left", padx=4)
        tk.Radiobutton(self.ust_cerceve, text="Mavi", variable=self.renk_degiskeni, value="blue").pack(side="left", padx=4)

        self.kalinlik_olcek = tk.Scale(self.ust_cerceve, from_=1, to=10, orient="horizontal", variable=self.kalinlik_degiskeni)
        self.kalinlik_olcek.pack(side="left", padx=6)

        self.temizle_dugmesi = tk.Button(self.ust_cerceve, text="Temizle", command=self.temizle)
        self.temizle_dugmesi.pack(side="left", padx=4)

        self.tuval = tk.Canvas(self.p, width=420, height=220, bg="white")
        self.tuval.pack(padx=8, pady=5)

        self.alt_etiket = tk.Label(self.p, textvariable=self.sayac_degiskeni)
        self.alt_etiket.pack(pady=4)

        self.tuval.bind("<Button-1>", self.basla)
        self.tuval.bind("<B1-Motion>", self.ciz)

    def basla(self, olay):
        self.son_x = olay.x
        self.son_y = olay.y

    def ciz(self, olay):
        self.tuval.create_line(
            self.son_x,
            self.son_y,
            olay.x,
            olay.y,
            fill=self.renk_degiskeni.get(),
            width=self.kalinlik_degiskeni.get()
        )
        self.son_x = olay.x
        self.son_y = olay.y
        self.cizgi_sayisi += 1
        self.sayac_degiskeni.set(f"{self.cizgi_sayisi} çizgi")

    def temizle(self):
        self.tuval.delete("all")
        self.cizgi_sayisi = 0
        self.sayac_degiskeni.set("0 çizgi")


if __name__ == "__main__":
    uygulama = CizimTahtasi()
    uygulama.p.mainloop()
