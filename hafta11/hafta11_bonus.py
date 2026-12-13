# Bonus - XOX oyunu
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox


class XOXOyunu:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("XOX")

        self.tahta = [[" "] * 3 for _ in range(3)]
        self.dugmeler = [[None] * 3 for _ in range(3)]
        self.sira = "X"
        self.oyun_bitti = False

        for i in range(3):
            for j in range(3):
                dugme = tk.Button(
                    self.p,
                    text=" ",
                    width=5,
                    height=2,
                    font=("Arial", 16),
                    command=lambda r=i, c=j: self.tikla(r, c)
                )
                dugme.grid(row=i, column=j, padx=3, pady=3)
                self.dugmeler[i][j] = dugme

    def kazanan(self):
        t = self.tahta
        hatlar = [satir for satir in t]
        hatlar += [[t[r][c] for r in range(3)] for c in range(3)]
        hatlar += [[t[i][i] for i in range(3)],
                   [t[i][2 - i] for i in range(3)]]
        for h in hatlar:
            if h[0] != " " and h.count(h[0]) == 3:
                return h[0]
        return None

    def tahta_dolu_mu(self):
        for satir in self.tahta:
            if " " in satir:
                return False
        return True

    def tikla(self, i, j):
        if self.oyun_bitti or self.tahta[i][j] != " ":
            return

        self.tahta[i][j] = self.sira
        self.dugmeler[i][j].config(text=self.sira)

        kazanan_oyuncu = self.kazanan()
        if kazanan_oyuncu is not None:
            self.oyun_bitti = True
            messagebox.showinfo("Oyun Bitti", f"{kazanan_oyuncu} kazandı!")
        elif self.tahta_dolu_mu():
            self.oyun_bitti = True
            messagebox.showinfo("Oyun Bitti", "Berabere!")
        else:
            if self.sira == "X":
                self.sira = "O"
            else:
                self.sira = "X"


if __name__ == "__main__":
    uygulama = XOXOyunu()
    uygulama.p.mainloop()
