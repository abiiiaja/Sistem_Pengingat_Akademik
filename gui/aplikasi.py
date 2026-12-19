import tkinter as tk
from tkinter import ttk

from gui.layar_login import LayarLogin
from gui.registri import LAYAR
from gui.tema import terapkanTema
from models.pengurus_kelas import PengurusKelas

NAMA_PERAN = {
    "Siswa": "Siswa",
    "PengurusKelas": "Pengurus Kelas",
    "Bendahara": "Bendahara",
}


class Aplikasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Digital Manajemen Kelas")
        self.geometry("1040x660")
        self.minsize(920, 580)
        terapkanTema(self)

        self.pengguna = None
        self.kaitMasuk = []
        self.kaitKeluar = []
        self._tombolMenu = {}
        self._area = None

        self._kontainer = ttk.Frame(self, style="Latar.TFrame")
        self._kontainer.pack(fill="both", expand=True)
        self.tampilkanLogin()

    def _kosongkan(self, bingkai):
        for anak in bingkai.winfo_children():
            anak.destroy()

    def tampilkanLogin(self):
        self.pengguna = None
        self._kosongkan(self._kontainer)
        LayarLogin(self._kontainer, self).pack(fill="both", expand=True)

    def masuk(self, pengguna):
        self.pengguna = pengguna
        self._bangunDasbor()
        for kait in self.kaitMasuk:
            kait(pengguna)

    def keluar(self):
        for kait in self.kaitKeluar:
            kait()
        self.tampilkanLogin()

    def _namaPeran(self):
        peran = NAMA_PERAN.get(type(self.pengguna).__name__, "Pengguna")
        if isinstance(self.pengguna, PengurusKelas):
            peran += f" ({self.pengguna.getJabatan()})"
        return peran

    def _bangunDasbor(self):
        self._kosongkan(self._kontainer)

        header = ttk.Frame(self._kontainer, style="Header.TFrame", padding=(20, 12))
        header.pack(fill="x")
        ttk.Label(header, text="Sistem Digital Manajemen Kelas",
                  style="Header.TLabel").pack(side="left")
        ttk.Button(header, text="Keluar", style="Keluar.TButton",
                   command=self.keluar).pack(side="right")
        ttk.Label(header, text=f"{self.pengguna.getNama()}  |  {self._namaPeran()}",
                  style="HeaderSub.TLabel").pack(side="right", padx=16)

        badan = ttk.Frame(self._kontainer, style="Latar.TFrame")
        badan.pack(fill="both", expand=True)

        sisi = ttk.Frame(badan, style="Sisi.TFrame", width=220)
        sisi.pack(side="left", fill="y")
        sisi.pack_propagate(False)

        self._area = ttk.Frame(badan, style="Latar.TFrame")
        self._area.pack(side="left", fill="both", expand=True)

        self._tombolMenu = {}
        menu = self.pengguna.tampilkanMenu()
        for nama in menu:
            tombol = ttk.Button(sisi, text=nama, style="Menu.TButton",
                                command=lambda n=nama: self.tampilkanLayar(n))
            tombol.pack(fill="x", pady=(1, 0))
            self._tombolMenu[nama] = tombol
        self.tampilkanLayar(menu[0])

    def tampilkanLayar(self, nama):
        for namaMenu, tombol in self._tombolMenu.items():
            tombol.configure(style="MenuAktif.TButton" if namaMenu == nama else "Menu.TButton")
        self._kosongkan(self._area)
        kelasLayar = LAYAR.get(nama)
        if kelasLayar is None:
            ttk.Label(self._area, text=f"Layar {nama} belum tersedia",
                      style="Ket.TLabel").pack(padx=24, pady=24, anchor="w")
            return
        kelasLayar(self._area, self).pack(fill="both", expand=True)
