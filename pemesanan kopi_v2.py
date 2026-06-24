import tkinter as tk
from tkinter import messagebox, ttk
import random
from datetime import datetime
from PIL import Image, ImageTk

# ==================== LOGIKA ====================
class Pesanan:
    def __init__(self):
        self.nama = self.minuman = self.kategori = self.makanan = ""
        self.topping = []
        self.gula = "Normal"

    def set_nama(self, n): self.nama = n.strip()
    def set_minuman(self, m): self.minuman = m
    def set_kategori(self, k): self.kategori = k
    def set_topping(self, t): self.topping = t
    def set_makanan(self, m): self.makanan = m
    def set_gula(self, g): self.gula = g

    HARGA_MAKANAN = {
        "- Tidak Ada -": 0,
        "🥐 Croissant": 18000,
        "🍰 Cheese Cake": 22000,
        "🧇 Waffle": 20000,
        "🥪 Sandwich": 25000,
        "🍩 Donut": 12000,
        "🥗 Salad Bowl": 28000,
        "🍫 Brownie": 15000,
        "🥞 Pancake": 19000,
    }

    def harga_makanan(self):
        return self.HARGA_MAKANAN.get(self.makanan, 0)

    def total(self):
        return 15000 + (5000 * len(self.topping)) + self.harga_makanan()

    def valid(self):
        if not self.nama: return False, "Nama kosong"
        if not self.minuman: return False, "Minuman kosong"
        if not self.kategori: return False, "Kategori kosong"
        return True, ""

    def struk(self):
        t = ", ".join(self.topping) if self.topping else "-"
        makanan_str = self.makanan if self.makanan and self.makanan != "- Tidak Ada -" else "-"
        return (f"Nama: {self.nama}\nKategori: {self.kategori}\n"
                f"Minuman: {self.minuman}\nGula: {self.gula}\n"
                f"Makanan: {makanan_str}\nTopping: {t}\n"
                f"Total: Rp{self.total():,}")


class TTD:
    def __init__(self, w=280, h=90):
        self.data, self.draw, self.w, self.h = [], False, w, h

    def start(self, x, y):
        self.draw = True
        self.lx = max(0, min(x, self.w))
        self.ly = max(0, min(y, self.h))

    def draw_to(self, x, y):
        if not self.draw: return False
        x, y = max(0, min(x, self.w)), max(0, min(y, self.h))
        self.data.append((self.lx, self.ly, x, y))
        self.lx, self.ly = x, y
        return True

    def stop(self): self.draw = False
    def clear(self): self.data.clear()


# ==================== GUI ====================
class App:
    # Tingkat gula dalam persen (0% - 100%)
    GULA_PERSEN = ["0% (No Sugar)", "25% (Very Less)", "50% (Less)", "75% (Normal)", "100% (Extra Sweet)"]

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ham coffee - Sistem Pemesanan")
        self.root.state("zoomed")  # Fullscreen
        self.root.bind("<Escape>", lambda e: self.root.state("normal"))

        self.bg_color    = "#3E2723"
        self.fg_color    = "#D4A373"
        self.frame_color = "#4E342E"
        self.entry_color = "#2C1A12"
        self.text_color  = "#EFEBE9"
        self.accent      = "#C8955C"

        self.root.configure(bg=self.bg_color)

        self.p   = Pesanan()
        self.ttd = TTD()
        self.tv  = {}

        self.bg_canvas = tk.Canvas(self.root, bg=self.bg_color, highlightthickness=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.bb = []
        for _ in range(25):
            x, y = random.randint(0, 1920), random.randint(0, 1080)
            r = random.randint(2, 7)
            b = self.bg_canvas.create_oval(x-r, y-r, x+r, y+r, fill=self.fg_color, outline="")
            self.bb.append({"id": b, "x": x, "y": y, "r": r, "sp": random.uniform(0.5, 2)})

        self.create_gui()
        self.animate()

    def animate(self):
        for b in self.bb:
            b["y"] -= b["sp"]
            if b["y"] + b["r"] < 0:
                b["y"] = 1080 + b["r"]
                b["x"] = random.randint(0, 1920)
            self.bg_canvas.coords(b["id"], b["x"]-b["r"], b["y"]-b["r"], b["x"]+b["r"], b["y"]+b["r"])
        self.root.after(50, self.animate)

    def create_gui(self):
        # ── Frame utama langsung tanpa scroll ──
        main_frame = tk.Frame(self.root, bg=self.frame_color, relief=tk.RAISED, bd=3)
        main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.70, relheight=0.85)  # Diperlebar jadi 0.85
        
        # ── HEADER (lebih compact) ──
        header = tk.Frame(main_frame, bg=self.fg_color, height=50)
        header.pack(fill="x", pady=(0, 6))
        header.pack_propagate(False)

        try:
            img = Image.open("amba.png").resize((50, 50))
            self.photo = ImageTk.PhotoImage(img)
            tk.Label(header, image=self.photo, bg=self.fg_color).place(x=12, rely=0.5, anchor="w")
        except:
            pass

        tk.Label(header, text="☕ ham coffee ☕", font=("Arial", 15, "bold"),
                 bg=self.fg_color, fg=self.bg_color).pack(expand=True, pady=(6, 0))
        tk.Label(header, text="Speciality Coffee & Tea", font=("Arial", 8),
                 bg=self.fg_color, fg=self.bg_color).pack()

        # ── CONTENT ──
        content = tk.Frame(main_frame, bg=self.frame_color)
        content.pack(fill="both", expand=True, padx=30, pady=10)

        def label(parent, text):
            tk.Label(parent, text=text, fg=self.fg_color,
                     bg=self.frame_color, font=("Arial", 8, "bold")).pack(anchor="w", pady=(5, 1))

        # ── Layout 2 kolom untuk Nama & Minuman ──
        top_row = tk.Frame(content, bg=self.frame_color)
        top_row.pack(fill="x", pady=(0, 2))

        # Kolom kiri: Nama
        left_col = tk.Frame(top_row, bg=self.frame_color)
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 15))

        tk.Label(left_col, text="Nama Pembeli", fg=self.fg_color,
                 bg=self.frame_color, font=("Arial", 8, "bold")).pack(anchor="w", pady=(5, 1))
        self.e_nama = tk.Entry(left_col, bg=self.entry_color, fg=self.text_color,
                               font=("Arial", 10), relief=tk.FLAT, bd=2)
        self.e_nama.pack(fill="x")

        tk.Label(left_col, text="Pilih Minuman", fg=self.fg_color,
                 bg=self.frame_color, font=("Arial", 8, "bold")).pack(anchor="w", pady=(6, 1))
        lb_frame = tk.Frame(left_col, bg=self.frame_color)
        lb_frame.pack(fill="x")
        sb = tk.Scrollbar(lb_frame, orient="vertical", bg=self.frame_color)
        self.lb = tk.Listbox(lb_frame, bg=self.entry_color, fg=self.text_color,
                             height=4, yscrollcommand=sb.set,
                             selectbackground=self.fg_color, selectforeground=self.bg_color,
                             font=("Arial", 9))
        sb.config(command=self.lb.yview)
        sb.pack(side="right", fill="y")
        self.lb.pack(side="left", fill="both", expand=True)
        for m in ["Americano", "Matcha Latte", "Caramel Macchiato", "Mocha",
                  "Bubble Tea", "Espresso", "Latte", "Cappuccino", "Frappuccino", "Smoothie"]:
            self.lb.insert("end", m)

        # Kolom kanan: Makanan + Kategori
        right_col = tk.Frame(top_row, bg=self.frame_color)
        right_col.pack(side="left", fill="both", expand=True)

        tk.Label(right_col, text="Pilih Makanan", fg=self.fg_color,
                 bg=self.frame_color, font=("Arial", 8, "bold")).pack(anchor="w", pady=(5, 1))
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Coffee.TCombobox",
                         fieldbackground=self.entry_color,
                         background=self.entry_color,
                         foreground=self.text_color,
                         selectbackground=self.fg_color,
                         selectforeground=self.bg_color,
                         arrowcolor=self.fg_color,
                         bordercolor=self.fg_color,
                         lightcolor=self.frame_color,
                         darkcolor=self.frame_color,
                         font=("Arial", 9))
        style.map("Coffee.TCombobox",
                  fieldbackground=[("readonly", self.entry_color)],
                  foreground=[("readonly", self.text_color)])

        makanan_list = list(Pesanan.HARGA_MAKANAN.keys())
        self.cb_makanan = ttk.Combobox(right_col, values=makanan_list, state="readonly",
                                        style="Coffee.TCombobox", font=("Arial", 9))
        self.cb_makanan.set("- Tidak Ada -")
        self.cb_makanan.pack(fill="x")

        tk.Label(right_col, text="Kategori", fg=self.fg_color,
                 bg=self.frame_color, font=("Arial", 8, "bold")).pack(anchor="w", pady=(6, 1))
        rf = tk.Frame(right_col, bg=self.frame_color)
        rf.pack(anchor="w")
        self.kat_var = tk.StringVar(value="1")  # pastikan kosong
        for i, k in enumerate(["Coffee", "Non-Coffee", "Tea"]):
             tk.Radiobutton(rf, text=k, variable=self.kat_var, value=k,
                   bg=self.frame_color, fg=self.text_color,
                   selectcolor=self.frame_color,
                   activebackground=self.frame_color, activeforeground=self.fg_color,
                   font=("Arial", 8)).grid(row=0, column=i, padx=4)

        # Topping
        label(content, "Topping (Rp 5.000/item)")
        cf = tk.Frame(content, bg=self.frame_color)
        cf.pack(pady=2)
        for i, t in enumerate(["Boba", "Jelly", "Susu", "Karamel", "Cheese"]):
            v = tk.BooleanVar()
            self.tv[t] = v
            tk.Checkbutton(cf, text=t, variable=v, bg=self.frame_color,
                           fg=self.text_color, selectcolor=self.frame_color,
                           activebackground=self.frame_color, activeforeground=self.fg_color,
                           font=("Arial", 8)).grid(row=0, column=i, sticky="w", padx=10, pady=1)

        # ── Tingkat Gula (dalam Persen) dengan Scale yang lebih panjang ──
        label(content, "Tingkat Gula (Persen)")
        gula_frame = tk.Frame(content, bg=self.frame_color)
        gula_frame.pack(fill="x", pady=5)

        # Label untuk menampilkan persentase gula yang dipilih (lebih besar)
        self.gula_label = tk.Label(gula_frame, text="🍬 50% (Normal Sugar)",
                                   fg=self.fg_color, bg=self.frame_color,
                                   font=("Arial", 11, "bold"), width=30)
        self.gula_label.pack(pady=(0, 5))

        # Scale untuk memilih persen (0-100) - DIPERPANJANG
        scale_row = tk.Frame(gula_frame, bg=self.frame_color)
        scale_row.pack(fill="x")
        tk.Label(scale_row, text="0% (No Sugar)", fg=self.text_color, bg=self.frame_color,
                 font=("Arial", 8, "bold")).pack(side="left")
        tk.Label(scale_row, text="100% (Extra Sweet)", fg=self.text_color, bg=self.frame_color,
                 font=("Arial", 8, "bold")).pack(side="right")

        # Scale dipanjangkan dari 360 menjadi 600
        self.gula_persen = tk.IntVar(value=50)  # Default 50%
        self.scale_gula = tk.Scale(gula_frame, from_=0, to=100,
                                   orient="horizontal", variable=self.gula_persen,
                                   command=self.update_gula_label,
                                   bg=self.frame_color, fg=self.text_color,
                                   troughcolor=self.entry_color,
                                   activebackground=self.fg_color,
                                   highlightthickness=0, sliderrelief=tk.FLAT,
                                   showvalue=False, length=600,  # Dipanjangkan dari 360 ke 600
                                   width=25)  # Lebar slider ditambah
        self.scale_gula.pack(pady=5)

        # Label kecil untuk step persen (lebih banyak titik)
        tick_frame = tk.Frame(gula_frame, bg=self.frame_color)
        tick_frame.pack(fill="x", pady=(2, 0))
        gula_icons = ["🚫", "💧", "💧💧", "🍬", "🍭", "🍫"]
        persen_labels = ["0%", "20%", "40%", "60%", "80%", "100%"]
        for icon, persen in zip(gula_icons, persen_labels):
            tk.Label(tick_frame, text=f"{icon}\n{persen}", fg=self.text_color,
                     bg=self.frame_color, font=("Arial", 8), justify="center").pack(side="left", expand=True)

        # ── Tanda Tangan (lebih kecil) ──
        label(content, "Tanda Tangan")
        ttd_row = tk.Frame(content, bg=self.frame_color)
        ttd_row.pack(pady=5)

        self.c_ttd = tk.Canvas(ttd_row, width=300, height=80, bg=self.entry_color,  # Diperbesar sedikit
                               highlightbackground=self.fg_color, highlightthickness=2)
        self.c_ttd.pack(side="left", padx=(0, 10))
        self.c_ttd.bind("<Button-1>", self.start_ttd)
        self.c_ttd.bind("<B1-Motion>", self.draw_ttd)
        self.c_ttd.bind("<ButtonRelease-1>", self.stop_ttd)

        tk.Button(ttd_row, text="🗑️\nHapus", command=self.clear_ttd,
                  bg=self.entry_color, fg=self.fg_color, font=("Arial", 9),
                  relief=tk.FLAT, cursor="hand2", width=7, height=3).pack(side="left")

        # ── Tombol Aksi ──
        btn_frame = tk.Frame(content, bg=self.frame_color)
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="PESAN SEKARANG", command=self.pesan,
                  bg=self.fg_color, fg=self.bg_color, font=("Arial", 11, "bold"),
                  padx=25, pady=8, relief=tk.RAISED, cursor="hand2",
                  activebackground=self.accent, activeforeground=self.bg_color).pack(side="left", padx=10)

        tk.Button(btn_frame, text="RESET FORM", command=self.reset,
                  bg=self.entry_color, fg=self.fg_color, font=("Arial", 11, "bold"),
                  padx=25, pady=8, relief=tk.RAISED, cursor="hand2",
                  activebackground=self.frame_color, activeforeground=self.text_color).pack(side="left", padx=10)

    def update_gula_label(self, val=None):
        """Update label gula berdasarkan persentase yang dipilih"""
        persen = self.gula_persen.get()
        if persen == 0:
            icon = "🚫"
            text = f"{icon} {persen}% (No Sugar)"
        elif persen <= 20:
            icon = "💧"
            text = f"{icon} {persen}% (Very Less Sugar)"
        elif persen <= 40:
            icon = "💧💧"
            text = f"{icon} {persen}% (Less Sugar)"
        elif persen <= 60:
            icon = "🍬"
            text = f"{icon} {persen}% (Normal Sugar)"
        elif persen <= 80:
            icon = "🍭"
            text = f"{icon} {persen}% (Extra Sugar)"
        else:
            icon = "🍫"
            text = f"{icon} {persen}% (Extra Sweet)"
        self.gula_label.config(text=text)

    def get_gula_text(self):
        """Mengambil teks gula lengkap untuk struk"""
        persen = self.gula_persen.get()
        if persen == 0:
            return f"{persen}% (No Sugar)"
        elif persen <= 20:
            return f"{persen}% (Very Less Sugar)"
        elif persen <= 40:
            return f"{persen}% (Less Sugar)"
        elif persen <= 60:
            return f"{persen}% (Normal Sugar)"
        elif persen <= 80:
            return f"{persen}% (Extra Sugar)"
        else:
            return f"{persen}% (Extra Sweet)"

    def start_ttd(self, e): self.ttd.start(e.x, e.y)
    def draw_ttd(self, e):
        if self.ttd.draw_to(e.x, e.y):
            x1, y1, x2, y2 = self.ttd.data[-1]
            self.c_ttd.create_line(x1, y1, x2, y2, width=2, fill=self.fg_color,
                                   capstyle=tk.ROUND, smooth=True)
    def stop_ttd(self, e): self.ttd.stop()
    def clear_ttd(self):
        self.ttd.clear()
        self.c_ttd.delete("all")

    def pesan(self):
        self.p.set_nama(self.e_nama.get())
        s = self.lb.curselection()
        self.p.set_minuman(self.lb.get(s[0]) if s else "")
        self.p.set_kategori(self.kat_var.get())
        self.p.set_topping([t for t, v in self.tv.items() if v.get()])
        self.p.set_makanan(self.cb_makanan.get())
        self.p.set_gula(self.get_gula_text())

        ok, msg = self.p.valid()
        if not ok:
            messagebox.showwarning("Error", msg, parent=self.root)
            return
        if not self.ttd.data:
            messagebox.showwarning("Error", "Tanda tangan kosong", parent=self.root)
            return

        self.show_loading()

    def show_loading(self):
        loading_win = tk.Toplevel(self.root)
        loading_win.title("Memproses Pesanan...")
        loading_win.configure(bg=self.frame_color)
        loading_win.resizable(False, False)
        loading_win.grab_set()

        w, h = 380, 200
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        loading_win.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

        tk.Label(loading_win, text="☕ ham coffee ☕", font=("Arial", 13, "bold"),
                 fg=self.fg_color, bg=self.frame_color).pack(pady=(20, 5))
        tk.Label(loading_win, text="Menyiapkan nota Anda...", font=("Arial", 9),
                 fg=self.text_color, bg=self.frame_color).pack()

        style = ttk.Style()
        style.configure("Coffee.Horizontal.TProgressbar",
                         troughcolor=self.entry_color,
                         background=self.fg_color,
                         bordercolor=self.frame_color,
                         lightcolor=self.fg_color,
                         darkcolor=self.accent,
                         thickness=18)

        pb = ttk.Progressbar(loading_win, style="Coffee.Horizontal.TProgressbar",
                              orient="horizontal", length=300, mode="determinate")
        pb.pack(pady=15)

        self.pct_label = tk.Label(loading_win, text="0%", font=("Arial", 9, "bold"),
                                  fg=self.fg_color, bg=self.frame_color)
        self.pct_label.pack()

        self._run_progress(loading_win, pb, 0)

    def _run_progress(self, win, pb, val):
        if val <= 100:
            pb["value"] = val
            self.pct_label.config(text=f"{val}%")
            win.after(25, lambda: self._run_progress(win, pb, val + 2))
        else:
            win.destroy()
            self.show_struk()

    def show_struk(self):
        struk_window = tk.Toplevel(self.root)

        struk_window.title("STRUK - ham coffee")
        struk_window.configure(bg=self.frame_color)

        w_width, w_height = 500, 600
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        struk_window.geometry(f"{w_width}x{w_height}+{(sw-w_width)//2}+{(sh-w_height)//2}")

        # ── Header struk ──
        header_frame = tk.Frame(struk_window, bg=self.fg_color, height=55)
        header_frame.pack(fill="x", pady=(0, 8))
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="☕ ham coffee ☕", font=("Arial", 13, "bold"),
                 bg=self.fg_color, fg=self.bg_color).pack(expand=True, pady=(6, 0))
        tk.Label(header_frame, text="Speciality Coffee & Tea", font=("Arial", 8),
                 bg=self.fg_color, fg=self.bg_color).pack()

        # ── Content struk ──
        inner = tk.Frame(struk_window, bg=self.frame_color)
        inner.pack(fill="both", expand=True, padx=20)

        tk.Frame(inner, height=1, bg=self.fg_color).pack(fill="x", pady=4)

        tanggal = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        makanan_str = self.p.makanan if self.p.makanan and self.p.makanan != "- Tidak Ada -" else "-"
        
        # Gunakan teks gula yang sudah disimpan di pesanan
        gula_text = self.p.gula
        persen = self.gula_persen.get()
        
        # Tentukan icon berdasarkan persen
        if persen == 0:
            gula_icon = "🚫"
        elif persen <= 20:
            gula_icon = "💧"
        elif persen <= 40:
            gula_icon = "💧💧"
        elif persen <= 60:
            gula_icon = "🍬"
        elif persen <= 80:
            gula_icon = "🍭"
        else:
            gula_icon = "🍫"

        struk_text = (
            f"\n📅 {tanggal}\n\n"
            f"👤 Nama      : {self.p.nama}\n"
            f"🥤 Minuman   : {self.p.minuman}\n"
            f"🍽️ Makanan   : {makanan_str}\n"
            f"📁 Kategori  : {self.p.kategori}\n"
            f"{gula_icon} Gula      : {gula_text}\n"
            f"🧁 Topping   : {', '.join(self.p.topping) if self.p.topping else '-'}\n\n"
            f"─────────────────────────────\n"
            f"💰 Minuman   : Rp 15,000\n"
            f"🍽️ Makanan   : Rp {self.p.harga_makanan():,}\n"
            f"🧁 Topping   : Rp {5000 * len(self.p.topping):,}\n"
            f"─────────────────────────────\n"
            f"💎 TOTAL     : Rp {self.p.total():,}\n"
            f"─────────────────────────────\n\n"
            f"✨ Terima kasih sudah memesan!\n"
            f"~ ham coffee ~\n"
        )

        tk.Label(inner, text=struk_text, font=("Courier New", 9),
                 fg=self.text_color, bg=self.frame_color, justify="left").pack(pady=2)

        tk.Frame(inner, height=1, bg=self.fg_color).pack(fill="x", pady=4)

        tk.Label(inner, text="✍️ Tanda Tangan", font=("Arial", 8, "bold"),
                 fg=self.fg_color, bg=self.frame_color).pack()

        sign_canvas = tk.Canvas(inner, width=300, height=80,
                                bg=self.entry_color, highlightthickness=0, bd=0)
        sign_canvas.pack(pady=6)
        for x1, y1, x2, y2 in self.ttd.data:
            sign_canvas.create_line(x1, y1, x2, y2, width=2, fill=self.fg_color,
                                    capstyle=tk.ROUND, smooth=True)

        tk.Frame(inner, height=1, bg=self.fg_color).pack(fill="x", pady=4)

        # Tombol tutup
        tk.Button(struk_window, text="TUTUP", command=struk_window.destroy,
                  bg=self.fg_color, fg=self.bg_color, font=("Arial", 9, "bold"),
                  padx=18, pady=4, relief=tk.RAISED, cursor="hand2",
                  activebackground=self.accent, activeforeground=self.bg_color).pack(pady=8)

    def reset(self):
        self.e_nama.delete(0, "end")
        self.lb.selection_clear(0, "end")
        self.kat_var.set("")
        for v in self.tv.values(): v.set(False)
        self.cb_makanan.set("- Tidak Ada -")
        self.gula_persen.set(50)  # Reset ke 50% (Normal)
        self.update_gula_label()
        self.clear_ttd()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = App()
    app.run()