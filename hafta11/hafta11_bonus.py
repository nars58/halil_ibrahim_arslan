# Bonus - XOX oyunu
# Halil İbrahim Arslan 20253004034

import tkinter as tk
from tkinter import messagebox


class XOXOyunu:
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("XOX")

        self.tahta = [[""] * 3 for _ in range(3)]
        self.dugmeler = [[None] * 3 for _ in range(3)]
        self.sira = "X"
        self.oyun_bitti = False

        for i in range(3):
            for j in range(3):
                dugme = tk.Button(
                    self.p,
                    text="",
                    width=5,
                    height=2,
                    font=("Arial", 16),
                    command=lambda r=i, c=j: self.tikla(r, c)
                )
                dugme.grid(row=i, column=j, padx=3, pady=3)
                self.dugmeler[i][j] = dugme

    def kazanan_var_mi(self, oyuncu):
        n = len(self.tahta)
        for i in range(n):
            if self.tahta[i][0] == oyuncu and self.tahta[i][1] == oyuncu and self.tahta[i][2] == oyuncu:
                return True
            if self.tahta[0][i] == oyuncu and self.tahta[1][i] == oyuncu and self.tahta[2][i] == oyuncu:
                return True
        if self.tahta[0][0] == oyuncu and self.tahta[1][1] == oyuncu and self.tahta[2][2] == oyuncu:
            return True
        if self.tahta[0][2] == oyuncu and self.tahta[1][1] == oyuncu and self.tahta[2][0] == oyuncu:
            return True
        return False

    def tahta_dolu_mu(self):
        for i in range(len(self.tahta)):
            for j in range(len(self.tahta[i])):
                if self.tahta[i][j] == "":
                    return False
        return True

    def tikla(self, i, j):
        if self.oyun_bitti or self.tahta[i][j] != "":
            return

        self.tahta[i][j] = self.sira
        self.dugmeler[i][j].config(text=self.sira)

        if self.kazanan_var_mi(self.sira):
            self.oyun_bitti = True
            messagebox.showinfo("Oyun Bitti", f"{self.sira} kazandı!")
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
