from tkinter import messagebox, ttk


def buatJudul(induk, judul, keterangan=""):
    bingkai = ttk.Frame(induk, style="Latar.TFrame")
    ttk.Label(bingkai, text=judul, style="Judul.TLabel").pack(anchor="w")
    if keterangan:
        ttk.Label(bingkai, text=keterangan, style="Ket.TLabel").pack(anchor="w", pady=(2, 0))
    return bingkai


def buatTabel(induk, kolom, tinggi=10):
    bingkai = ttk.Frame(induk, style="Latar.TFrame")
    tabel = ttk.Treeview(bingkai, columns=[k[0] for k in kolom], show="headings",
                         height=tinggi, selectmode="browse")
    for idKolom, teks, lebar in kolom:
        tabel.heading(idKolom, text=teks)
        tabel.column(idKolom, width=lebar, anchor="w")
    gulir = ttk.Scrollbar(bingkai, orient="vertical", command=tabel.yview)
    tabel.configure(yscrollcommand=gulir.set)
    tabel.pack(side="left", fill="both", expand=True)
    gulir.pack(side="right", fill="y")
    return bingkai, tabel


def isiTabel(tabel, baris):
    tabel.delete(*tabel.get_children())
    for indeks, nilai in enumerate(baris):
        tabel.insert("", "end", iid=str(indeks), values=nilai)


def indeksTerpilih(tabel):
    pilihan = tabel.selection()
    return int(pilihan[0]) if pilihan else None


def tampilkanPeringatan(pesan):
    messagebox.showwarning("Periksa Data", pesan)


def tampilkanInfo(pesan):
    messagebox.showinfo("Informasi", pesan)
