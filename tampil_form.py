
import tkinter as tk
from tkinter import ttk, messagebox
import config
from form_member import show_member_form

class TampilForm(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill="both", expand=True)
        toolbar = ttk.Frame(self)
        toolbar.pack(fill="x", pady=6)
        ttk.Button(toolbar, text="Refresh", command=self.load_table).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Tambah", command=lambda: show_member_form(self.parent, self.load_table)).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Edit", command=self.edit_selected).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Hapus", command=self.delete_selected).pack(side="left", padx=4)
        ttk.Button(toolbar, text="Hitung BMI", command=self.open_bmi).pack(side="left", padx=4)

        cols = ("id","nama","alamat","no_telp","paket","tanggal_mulai")
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.tree.heading(c, text=c.upper())
            self.tree.column(c, width=120, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=6, pady=6)
        self.load_table()

    def load_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        conn = config.get_connection()
        cur = conn.cursor()
        for row in cur.execute("SELECT * FROM member"):
            self.tree.insert("", "end", values=(row["id"], row["nama"], row["alamat"], row["no_telp"], row["paket"], row["tanggal_mulai"]))
        conn.close()

    def get_selected_member(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Pilih", "Pilih baris terlebih dahulu.")
            return None
        item = self.tree.item(sel[0])
        rowid = item['values'][0]
        conn = config.get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM member WHERE id=?", (rowid,))
        r = cur.fetchone()
        conn.close()
        return r

    def edit_selected(self):
        r = self.get_selected_member()
        if r:
            show_member_form(self.parent, self.load_table, r)

    def delete_selected(self):
        r = self.get_selected_member()
        if not r:
            return
        if messagebox.askyesno("Konfirmasi", "Hapus member terpilih?"):
            conn = config.get_connection()
            cur = conn.cursor()
            cur.execute("DELETE FROM member WHERE id=?", (r['id'],))
            conn.commit()
            conn.close()
            self.load_table()

    def open_bmi(self):
        from hitung_bmi import show_bmi_window
        show_bmi_window(self.parent)
