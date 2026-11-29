# Görev 2 - VKİ hesaplayıcı
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox


class VKI:
    def __init__(self, kilo, boy_cm):
        self.kilo = kilo
        self.boy_cm = boy_cm

    def deger(self):
        boy_m = self.boy_cm / 100
        return self.kilo / (boy_m * boy_m)

    def durum(self):
        vki = self.deger()
        if vki < 18.5:
            return "Zayıf"
        elif vki < 25:
            return "Normal"
        elif vki < 30:
            return "Fazla kilolu"
        else:
            return "Obez"

    def renk(self):
        d = self.durum()
        if d == "Zayıf":
            return "blue"
        elif d == "Normal":
            return "green"
        elif d == "Fazla kilolu":
            return "orange"
        else:
            return "red"


class VKIPenceresi:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("VKİ")

        self.kilo_degiskeni = tk.DoubleVar(value=70.0)
        self.boy_degiskeni = tk.IntVar(value=175)
        self.sonuc_degiskeni = tk.StringVar()

        tk.Label(self.p, text="Kilo (kg)").grid(row=0, column=0, padx=8, pady=5)
        self.kilo_giris = tk.Entry(self.p, textvariable=self.kilo_degiskeni, width=10)
        self.kilo_giris.grid(row=0, column=1, padx=8, pady=5)

        tk.Label(self.p, text="Boy (cm)").grid(row=1, column=0, padx=8, pady=5)
        self.boy_olcek = tk.Scale(self.p, from_=140, to=210, orient="horizontal", variable=self.boy_degiskeni)
        self.boy_olcek.grid(row=1, column=1, padx=8, pady=5)

        self.dugme = tk.Button(self.p, text="Hesapla", command=self.hesapla)
        self.dugme.grid(row=2, column=0, columnspan=2, pady=5)

        self.sonuc_etiketi = tk.Label(self.p, textvariable=self.sonuc_degiskeni)
        self.sonuc_etiketi.grid(row=3, column=0, columnspan=2, padx=8, pady=8)

    def hesapla(self):
        try:
            kilo = float(self.kilo_degiskeni.get())
            boy = int(self.boy_degiskeni.get())
            if kilo <= 0:
                messagebox.showerror("Hata", "Kilo pozitif bir sayı olmalıdır.")
                return
            model = VKI(kilo, boy)
            self.sonuc_degiskeni.set(f"VKİ: {model.deger():.2f} · {model.durum()}")
            self.sonuc_etiketi.config(fg=model.renk())
        except tk.TclError:
            messagebox.showerror("Hata", "Lütfen geçerli bir kilo girin.")


if __name__ == "__main__":
    uygulama = VKIPenceresi()
    uygulama.p.mainloop()
