from tkinter import ttk

FONT = "Helvetica"

WARNA = {
    "latar": "#F3F5FB",
    "kartu": "#FFFFFF",
    "utama": "#3949AB",
    "utamaGelap": "#283593",
    "utamaTerang": "#5C6BC0",
    "aksen": "#FFB300",
    "teks": "#1F2937",
    "teksRedup": "#6B7280",
    "garis": "#E3E7F1",
    "sukses": "#2E7D32",
    "bahaya": "#C62828",
}


def terapkanTema(jendela):
    jendela.configure(background=WARNA["latar"])
    gaya = ttk.Style(jendela)
    gaya.theme_use("clam")
    gaya.configure(".", font=(FONT, 10), background=WARNA["latar"],
                   foreground=WARNA["teks"], bordercolor=WARNA["garis"])

    gaya.configure("Latar.TFrame", background=WARNA["latar"])
    gaya.configure("Kartu.TFrame", background=WARNA["kartu"])
    gaya.configure("Header.TFrame", background=WARNA["utama"])
    gaya.configure("Sisi.TFrame", background=WARNA["utamaGelap"])

    gaya.configure("Judul.TLabel", font=(FONT, 18, "bold"), foreground=WARNA["utamaGelap"])
    gaya.configure("Ket.TLabel", foreground=WARNA["teksRedup"])
    gaya.configure("Galat.TLabel", foreground=WARNA["bahaya"])
    gaya.configure("Kartu.TLabel", background=WARNA["kartu"])
    gaya.configure("KartuRedup.TLabel", background=WARNA["kartu"], foreground=WARNA["teksRedup"])
    gaya.configure("JudulKartu.TLabel", background=WARNA["kartu"], foreground=WARNA["utamaGelap"],
                   font=(FONT, 17, "bold"))
    gaya.configure("GalatKartu.TLabel", background=WARNA["kartu"], foreground=WARNA["bahaya"])
    gaya.configure("SuksesKartu.TLabel", background=WARNA["kartu"], foreground=WARNA["sukses"])
    gaya.configure("Header.TLabel", background=WARNA["utama"], foreground="white",
                   font=(FONT, 13, "bold"))
    gaya.configure("HeaderSub.TLabel", background=WARNA["utama"], foreground="#C5CAE9")

    gaya.configure("Kartu.TCheckbutton", background=WARNA["kartu"])
    gaya.configure("Latar.TRadiobutton", background=WARNA["latar"])

    gaya.configure("Utama.TButton", background=WARNA["utama"], foreground="white",
                   font=(FONT, 10, "bold"), padding=(16, 8), borderwidth=0)
    gaya.map("Utama.TButton", background=[("active", WARNA["utamaGelap"])])
    gaya.configure("Sekunder.TButton", background=WARNA["garis"], foreground=WARNA["teks"],
                   padding=(14, 8), borderwidth=0)
    gaya.map("Sekunder.TButton", background=[("active", "#D5DAEA")])
    gaya.configure("Keluar.TButton", background=WARNA["utamaGelap"], foreground="white",
                   padding=(14, 6), borderwidth=0)
    gaya.map("Keluar.TButton", background=[("active", WARNA["utamaTerang"])])

    gaya.configure("Menu.TButton", background=WARNA["utamaGelap"], foreground="white",
                   anchor="w", padding=(18, 12), borderwidth=0, font=(FONT, 10))
    gaya.map("Menu.TButton", background=[("active", WARNA["utamaTerang"])])
    gaya.configure("MenuAktif.TButton", background=WARNA["utamaTerang"], foreground="white",
                   anchor="w", padding=(18, 12), borderwidth=0, font=(FONT, 10, "bold"))
    gaya.map("MenuAktif.TButton", background=[("active", WARNA["utamaTerang"])])

    gaya.configure("Treeview", rowheight=30, background=WARNA["kartu"],
                   fieldbackground=WARNA["kartu"], bordercolor=WARNA["garis"])
    gaya.configure("Treeview.Heading", background=WARNA["utama"], foreground="white",
                   font=(FONT, 10, "bold"), padding=(8, 6))
    gaya.map("Treeview.Heading", background=[("active", WARNA["utamaGelap"])])
    gaya.map("Treeview", background=[("selected", WARNA["utamaTerang"])],
             foreground=[("selected", "white")])
