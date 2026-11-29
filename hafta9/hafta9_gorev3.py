# Görev 3 - Vigenere arayüzü
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox
from vigenere_modulu import vigenere


class VigenereArayuzu:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Vigenere")

        self.metin_degiskeni = tk.StringVar()
        self.anahtar_degiskeni = tk.StringVar()
        self.sonuc_degiskeni = tk.StringVar()

        tk.Label(self.p, text="Metin:").grid(row=0, column=0, padx=8, pady=5)
        self.metin_giris = tk.Entry(self.p, textvariable=self.metin_degiskeni, width=22)
        self.metin_giris.grid(row=0, column=1, padx=8, pady=5)

        tk.Label(self.p, text="Anahtar:").grid(row=1, column=0, padx=8, pady=5)
        self.anahtar_giris = tk.Entry(self.p, textvariable=self.anahtar_degiskeni, width=22)
        self.anahtar_giris.grid(row=1, column=1, padx=8, pady=5)

        self.dugme_sifrele = tk.Button(self.p, text="Şifrele", command=self.sifrele, width=10)
        self.dugme_sifrele.grid(row=2, column=0, padx=5, pady=5)

        self.dugme_coz = tk.Button(self.p, text="Çöz", command=self.coz, width=10)
        self.dugme_coz.grid(row=2, column=1, padx=5, pady=5)

        self.sonuc_etiketi = tk.Label(self.p, textvariable=self.sonuc_degiskeni)
        self.sonuc_etiketi.grid(row=3, column=0, columnspan=2, padx=8, pady=8)

        self.p.bind("<Return>", self.sifrele)

    def sifrele(self, olay=None):
        metin = self.metin_degiskeni.get()
        anahtar = self.anahtar_degiskeni.get()
        if anahtar == "" or not anahtar.isalpha():
            messagebox.showerror("Hata", "Anahtar boş olamaz ve yalnızca harflerden oluşmalıdır.")
            return
        self.sonuc_degiskeni.set(vigenere(metin, anahtar, 1))

    def coz(self):
        metin = self.metin_degiskeni.get()
        anahtar = self.anahtar_degiskeni.get()
        if anahtar == "" or not anahtar.isalpha():
            messagebox.showerror("Hata", "Anahtar boş olamaz ve yalnızca harflerden oluşmalıdır.")
            return
        self.sonuc_degiskeni.set(vigenere(metin, anahtar, -1))


if __name__ == "__main__":
    uygulama = VigenereArayuzu()
    uygulama.p.mainloop()
