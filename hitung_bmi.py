
import tkinter as tk
from tkinter import ttk, messagebox

def show_bmi_window(parent):
    win = tk.Toplevel(parent)
    win.title("Hitung BMI")
    win.geometry("300x220")
    ttk.Label(win, text="Berat (kg):").pack(pady=(10,0))
    berat = tk.StringVar()
    ttk.Entry(win, textvariable=berat).pack()

    ttk.Label(win, text="Tinggi (cm):").pack(pady=(10,0))
    tinggi = tk.StringVar()
    ttk.Entry(win, textvariable=tinggi).pack()

    result = ttk.Label(win, text="")
    result.pack(pady=10)

    def calc():
        try:
            b = float(berat.get())
            t = float(tinggi.get())/100.0
            if t <= 0:
                raise ValueError
            bmi = b / (t*t)
            if bmi < 18.5:
                ket = "Kurus"
            elif bmi < 25:
                ket = "Normal"
            elif bmi < 30:
                ket = "Gemuk (Overweight)"
            else:
                ket = "Obesitas"
            result.config(text=f"BMI: {bmi:.2f} ({ket})")
        except Exception:
            messagebox.showerror("Error", "Masukkan berat dan tinggi yang valid (angka).")

    ttk.Button(win, text="Hitung", command=calc).pack(pady=5)
    ttk.Button(win, text="Tutup", command=win.destroy).pack(pady=5)
    win.transient(parent)
    win.grab_set()
    win.wait_window()
