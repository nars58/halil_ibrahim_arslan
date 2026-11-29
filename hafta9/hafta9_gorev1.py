# Görev 1 - Sıcaklık dönüştürücü
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox


class SicaklikDonusturucu:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Sıcaklık")

        self.giris_degiskeni = tk.StringVar()
        self.sonuc_degiskeni = tk.StringVar()

        self.giris = tk.Entry(self.p, textvariable=self.giris_degiskeni, width=18)
        self.giris.grid(row=0, column=0, columnspan=2, padx=10, pady=8)

        self.dugme_cf = tk.Button(self.p, text="°C -> °F", command=self.c_den_f, width=8)
        self.dugme_cf.grid(row=1, column=0, padx=5, pady=5)

        self.dugme_fc = tk.Button(self.p, text="°F -> °C", command=self.f_den_c, width=8)
        self.dugme_fc.grid(row=1, column=1, padx=5, pady=5)

        self.sonuc_etiketi = tk.Label(self.p, textvariable=self.sonuc_degiskeni)
        self.sonuc_etiketi.grid(row=2, column=0, columnspan=2, padx=10, pady=8)

    def c_den_f(self):
        try:
            c = float(self.giris_degiskeni.get())
            f = c * 9 / 5 + 32
            self.sonuc_degiskeni.set(f"{c:.2f} °C = {f:.2f} °F")
        except ValueError:
            messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin.")

    def f_den_c(self):
        try:
            f = float(self.giris_degiskeni.get())
            c = (f - 32) * 5 / 9
            self.sonuc_degiskeni.set(f"{f:.2f} °F = {c:.2f} °C")
        except ValueError:
            messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin.")


if __name__ == "__main__":
    uygulama = SicaklikDonusturucu()
    uygulama.p.mainloop()
