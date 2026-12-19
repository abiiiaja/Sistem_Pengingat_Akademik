import tkinter as tk
from tkinter import ttk

from layanan import penyimpanan
from layanan.data_contoh import AKUN_CONTOH, PASSWORD_CONTOH


class LayarLogin(ttk.Frame):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, style="Latar.TFrame")
        self._aplikasi = aplikasi
        self._varId = tk.StringVar()
        self._varPassword = tk.StringVar()

        kartu = ttk.Frame(self, style="Kartu.TFrame", padding=36)
        kartu.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(kartu, text="Sistem Digital Manajemen Kelas",
                  style="JudulKartu.TLabel").pack(anchor="w")
        ttk.Label(kartu, text="Jadwal, tugas, dan kas kelas dalam satu aplikasi",
                  style="KartuRedup.TLabel").pack(anchor="w", pady=(2, 20))

        ttk.Label(kartu, text="ID Pengguna", style="Kartu.TLabel").pack(anchor="w")
        entryId = ttk.Entry(kartu, textvariable=self._varId, width=36)
        entryId.pack(fill="x", pady=(2, 12))

        ttk.Label(kartu, text="Password", style="Kartu.TLabel").pack(anchor="w")
        entryPassword = ttk.Entry(kartu, textvariable=self._varPassword, show="*", width=36)
        entryPassword.pack(fill="x", pady=(2, 8))

        self._pesan = ttk.Label(kartu, text="", style="GalatKartu.TLabel")
        self._pesan.pack(anchor="w", pady=(0, 8))

        ttk.Button(kartu, text="Masuk", style="Utama.TButton",
                   command=self._masuk).pack(fill="x")

        ttk.Label(kartu, text=f"Akun contoh, password: {PASSWORD_CONTOH}",
                  style="KartuRedup.TLabel").pack(anchor="w", pady=(18, 2))
        for idAkun, nama, peran in AKUN_CONTOH:
            ttk.Label(kartu, text=f"{idAkun}  {nama}  -  {peran}",
                      style="KartuRedup.TLabel").pack(anchor="w")

        for entry in (entryId, entryPassword):
            entry.bind("<Return>", lambda _: self._masuk())
        entryId.focus_set()

    def _masuk(self):
        idPengguna = self._varId.get().strip()
        password = self._varPassword.get()
        if not idPengguna or not password:
            self._pesan.config(text="ID dan password wajib diisi")
            return
        pengguna = penyimpanan.autentikasi(idPengguna, password)
        if pengguna is None:
            self._varPassword.set("")
            self._pesan.config(text="ID atau password salah")
            return
        self._aplikasi.masuk(pengguna)
