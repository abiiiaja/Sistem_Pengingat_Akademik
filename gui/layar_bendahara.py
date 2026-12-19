import tkinter as tk
from tkinter import ttk

from gui.komponen import (buatJudul, buatTabel, indeksTerpilih, isiTabel,
                          tampilkanInfo, tampilkanPeringatan)
from layanan import penyimpanan
from models.pembayaran_kas import formatRupiah
from models.siswa import Siswa


def bacaNominal(teks):
    bersih = teks.lower().replace("rp", "").replace(".", "").replace(",", ".").strip()
    try:
        nilai = float(bersih)
    except ValueError:
        raise ValueError("Nominal harus berupa angka, contoh 5000")
    return int(nilai) if nilai == int(nilai) else nilai


class LayarDasarBendahara(ttk.Frame):
    def __init__(self, induk, aplikasi, judul, keterangan):
        super().__init__(induk, style="Latar.TFrame", padding=24)
        self._bendahara = aplikasi.pengguna
        buatJudul(self, judul, keterangan).pack(anchor="w", pady=(0, 14))


class LayarCatatKas(LayarDasarBendahara):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Catat Pembayaran Kas",
                         "Catat pembayaran kas siswa atau tagihan yang belum lunas")
        self._siswa = penyimpanan.cariSemua(Siswa)
        self._label = {f"{s.getIdPengguna()} - {s.getNama()}": s for s in self._siswa}
        self._pilihan = tk.StringVar()
        self._nominal = tk.StringVar()
        self._periode = tk.StringVar()
        self._lunas = tk.BooleanVar(value=True)

        kartu = ttk.Frame(self, style="Kartu.TFrame", padding=24)
        kartu.pack(anchor="w")

        ttk.Label(kartu, text="Siswa", style="Kartu.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Combobox(kartu, values=list(self._label), textvariable=self._pilihan,
                     state="readonly", width=30).grid(row=1, column=0, sticky="w", pady=(4, 12))

        ttk.Label(kartu, text="Nominal (Rp)", style="Kartu.TLabel").grid(row=2, column=0, sticky="w")
        ttk.Entry(kartu, textvariable=self._nominal, width=32).grid(row=3, column=0, sticky="w", pady=(4, 12))

        ttk.Label(kartu, text="Periode (kosongkan untuk otomatis, contoh Minggu ke-3)",
                  style="Kartu.TLabel").grid(row=4, column=0, sticky="w")
        ttk.Entry(kartu, textvariable=self._periode, width=32).grid(row=5, column=0, sticky="w", pady=(4, 12))

        ttk.Checkbutton(kartu, text="Sudah lunas", variable=self._lunas,
                        style="Kartu.TCheckbutton").grid(row=6, column=0, sticky="w", pady=(0, 14))
        ttk.Button(kartu, text="Catat", style="Utama.TButton",
                   command=self._catat).grid(row=7, column=0, sticky="w")

        self._hasil = ttk.Label(kartu, text="", style="SuksesKartu.TLabel")
        self._hasil.grid(row=8, column=0, sticky="w", pady=(12, 0))

    def _catat(self):
        siswa = self._label.get(self._pilihan.get())
        try:
            pembayaran = self._bendahara.mencatatPembayaranKas(
                siswa, bacaNominal(self._nominal.get()), self._periode.get(), self._lunas.get())
        except ValueError as galat:
            tampilkanPeringatan(str(galat))
            return
        self._hasil.config(text=f"Tercatat untuk {siswa.getNama()}: {pembayaran.menampilkanStatusKas()}")
        self._nominal.set("")
        self._periode.set("")


class LayarPantauKas(LayarDasarBendahara):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Pantau Kas",
                         "Rekap pembayaran dan tunggakan. Pilih siswa untuk melihat rincian.")
        self._rekap = []
        self._kas = []

        bingkaiRekap, self._tabelRekap = buatTabel(
            self, [("siswa", "Siswa", 220), ("terbayar", "Terbayar", 160), ("tunggakan", "Tunggakan", 160)],
            tinggi=4)
        bingkaiRekap.pack(fill="x")
        self._tabelRekap.bind("<<TreeviewSelect>>", self._pilihSiswa)

        self._total = ttk.Label(self, text="", style="Ket.TLabel")
        self._total.pack(anchor="w", pady=(6, 10))

        ttk.Button(self, text="Tandai Lunas", style="Utama.TButton",
                   command=self._tandaiLunas).pack(side="bottom", anchor="w", pady=(10, 0))

        bingkaiRinci, self._tabelRinci = buatTabel(
            self, [("periode", "Periode", 200), ("nominal", "Nominal", 160), ("status", "Status", 140)],
            tinggi=5)
        bingkaiRinci.pack(fill="both", expand=True)
        self._muat()

    def _muat(self, pilihanSiswa=None):
        self._rekap = self._bendahara.memonitorKas()
        isiTabel(self._tabelRekap, [
            (s.getNama(), formatRupiah(terbayar), formatRupiah(tunggakan))
            for s, terbayar, tunggakan in self._rekap])
        totalTunggakan = sum(tunggakan for _, _, tunggakan in self._rekap)
        self._total.config(text=f"Total tunggakan kelas: {formatRupiah(totalTunggakan)}")
        if pilihanSiswa is not None:
            self._tabelRekap.selection_set(str(pilihanSiswa))
        else:
            isiTabel(self._tabelRinci, [])
            self._kas = []

    def _pilihSiswa(self, _):
        indeks = indeksTerpilih(self._tabelRekap)
        if indeks is None:
            return
        self._kas = self._rekap[indeks][0].getDaftarKas()
        isiTabel(self._tabelRinci, [
            (p.getPeriode(), formatRupiah(p.getNominal()),
             "Lunas" if p.isStatusLunas() else "Belum lunas") for p in self._kas])

    def _tandaiLunas(self):
        indeksSiswa = indeksTerpilih(self._tabelRekap)
        indeksKas = indeksTerpilih(self._tabelRinci)
        if indeksSiswa is None or indeksKas is None:
            tampilkanPeringatan("Pilih siswa dan baris pembayaran yang akan ditandai lunas.")
            return
        self._bendahara.melunasiPembayaran(self._kas[indeksKas])
        self._muat(indeksSiswa)
        self._pilihSiswa(None)
        tampilkanInfo("Pembayaran ditandai lunas.")
