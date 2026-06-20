
import tkinter as tk
from tkinter import ttk, messagebox
import config
import datetime

def show_member_form(parent, refresh_callback=None, member=None):
    win = tk.Toplevel(parent)
    win.title("Form Member")
    win.geometry("400x420")

    labels = ["Nama", "Alamat", "No. Telp", "Paket", "Tanggal Mulai (YYYY-MM-DD)", "Umur", "Berat (kg)", "Tinggi (cm)"]
    vars = [tk.StringVar() for _ in labels]
    for i, lab in enumerate(labels):
        ttk.Label(win, text=lab+":").pack(anchor="w", padx=12, pady=(10 if i==0 else 4,0))
        ttk.Entry(win, textvariable=vars[i]).pack(fill="x", padx=12)

    if member:
        vars[0].set(member['nama'])
        vars[1].set(member['alamat'])
        vars[2].set(member['no_telp'])
        vars[3].set(member['paket'])
        vars[4].set(member['tanggal_mulai'])
        vars[5].set(str(member['umur']))
        vars[6].set(str(member['berat']))
        vars[7].set(str(member['tinggi']))

    def save():
        try:
            nama = vars[0].get().strip()
            alamat = vars[1].get().strip()
            no_telp = vars[2].get().strip()
            paket = vars[3].get().strip()
            tanggal_mulai = vars[4].get().strip() or datetime.date.today().isoformat()
            umur = int(vars[5].get() or 0)
            berat = float(vars[6].get() or 0)
            tinggi = float(vars[7].get() or 0)
            conn = config.get_connection()
            cur = conn.cursor()
            if member:
                cur.execute("""UPDATE member SET nama=?, alamat=?, no_telp=?, paket=?, tanggal_mulai=?, umur=?, berat=?, tinggi=? WHERE id=?""",
                            (nama, alamat, no_telp, paket, tanggal_mulai, umur, berat, tinggi, member['id']))
            else:
                cur.execute("""INSERT INTO member (nama, alamat, no_telp, paket, tanggal_mulai, umur, berat, tinggi)
                               VALUES (?,?,?,?,?,?,?,?)""",
                            (nama, alamat, no_telp, paket, tanggal_mulai, umur, berat, tinggi))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sukses", "Data member tersimpan.")
            if refresh_callback:
                refresh_callback()
            win.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan: {e}")

    ttk.Button(win, text="Simpan", command=save).pack(pady=12)
    ttk.Button(win, text="Batal", command=win.destroy).pack()
    win.transient(parent)
    win.grab_set()
    win.wait_window()
