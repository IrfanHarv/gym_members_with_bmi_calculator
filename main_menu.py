
import tkinter as tk
from tkinter import ttk
from tampil_form import TampilForm
import config

class MainMenu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gym Management - Python Tkinter")
        self.geometry("900x520")
        self.minsize(640,420)
        config.init_db()
        TampilForm(self)
        ttk.Button(self, text="Keluar", command=self.quit).pack(side="bottom", pady=6)
