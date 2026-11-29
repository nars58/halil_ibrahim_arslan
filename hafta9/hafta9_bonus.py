# Bonus - Kesir hesap makinesi
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox


class Kesir:
    def __init__(self, pay, payda=1):
        if payda == 0:
            raise ValueError("Payda 0 olamaz")
        if payda < 0:
            pay = -pay
            payda = -payda
        a = abs(pay)
        b = abs(payda)
        while b != 0:
            a, b = b, a % b
        self.pay = pay // a
        self.payda = payda // a

    def __str__(self):
        if self.payda == 1:
            return f"{self.pay}"
        return f"{self.pay}/{self.payda}"

    def __add__(self, diger):
        return Kesir(self.pay * diger.payda + diger.pay * self.payda, self.payda * diger.payda)

    def __sub__(self, diger):
        return Kesir(self.pay * diger.payda - diger.pay * self.payda, self.payda * diger.payda)

    def __mul__(self, diger):
        return Kesir(self.pay * diger.pay, self.payda * diger.payda)

    def __truediv__(self, diger):
        return Kesir(self.pay * diger.payda, self.payda * diger.pay)


class KesirHesapMakinesi:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Kesir Hesap Makinesi")

        self.pay1_degiskeni = tk.StringVar(value="3")
        self.payda1_degiskeni = tk.StringVar(value="4")
        self.pay2_degiskeni = tk.StringVar(value="3")
        self.payda2_degiskeni = tk.StringVar(value="8")
        self.sonuc_degiskeni = tk.StringVar(value="Sonuç: ")

        tk.Label(self.p, text="1. Kesir (Pay / Payda):").grid(row=0, column=0, padx=6, pady=5)
        tk.Entry(self.p, textvariable=self.pay1_degiskeni, width=6).grid(row=0, column=1, padx=4, pady=5)
        tk.Entry(self.p, textvariable=self.payda1_degiskeni, width=6).grid(row=0, column=2, padx=4, pady=5)

        tk.Label(self.p, text="2. Kesir (Pay / Payda):").grid(row=1, column=0, padx=6, pady=5)
        tk.Entry(self.p, textvariable=self.pay2_degiskeni, width=6).grid(row=1, column=1, padx=4, pady=5)
        tk.Entry(self.p, textvariable=self.payda2_degiskeni, width=6).grid(row=1, column=2, padx=4, pady=5)

        self.dugme_cerceve = tk.Frame(self.p)
        self.dugme_cerceve.grid(row=2, column=0, columnspan=3, pady=6)

        tk.Button(self.dugme_cerceve, text="+", width=4, command=self.topla).pack(side="left", padx=3)
        tk.Button(self.dugme_cerceve, text="-", width=4, command=self.cikar).pack(side="left", padx=3)
        tk.Button(self.dugme_cerceve, text="×", width=4, command=self.carp).pack(side="left", padx=3)
        tk.Button(self.dugme_cerceve, text="÷", width=4, command=self.bol).pack(side="left", padx=3)

        self.sonuc_etiketi = tk.Label(self.p, textvariable=self.sonuc_degiskeni)
        self.sonuc_etiketi.grid(row=3, column=0, columnspan=3, pady=8)

    def kesirleri_al(self):
        p1 = int(self.pay1_degiskeni.get())
        pd1 = int(self.payda1_degiskeni.get())
        p2 = int(self.pay2_degiskeni.get())
        pd2 = int(self.payda2_degiskeni.get())
        return Kesir(p1, pd1), Kesir(p2, pd2)

    def topla(self):
        try:
            k1, k2 = self.kesirleri_al()
            self.sonuc_degiskeni.set(f"Sonuç: {k1 + k2}")
        except ValueError:
            messagebox.showerror("Hata", "Geçerli tam sayılar girin ve payda 0 olmasın.")

    def cikar(self):
        try:
            k1, k2 = self.kesirleri_al()
            self.sonuc_degiskeni.set(f"Sonuç: {k1 - k2}")
        except ValueError:
            messagebox.showerror("Hata", "Geçerli tam sayılar girin ve payda 0 olmasın.")

    def carp(self):
        try:
            k1, k2 = self.kesirleri_al()
            self.sonuc_degiskeni.set(f"Sonuç: {k1 * k2}")
        except ValueError:
            messagebox.showerror("Hata", "Geçerli tam sayılar girin ve payda 0 olmasın.")

    def bol(self):
        try:
            k1, k2 = self.kesirleri_al()
            self.sonuc_degiskeni.set(f"Sonuç: {k1 / k2}")
        except ValueError:
            messagebox.showerror("Hata", "Bölme işleminde payda veya bölen 0 olamaz.")


if __name__ == "__main__":
    uygulama = KesirHesapMakinesi()
    uygulama.p.mainloop()
