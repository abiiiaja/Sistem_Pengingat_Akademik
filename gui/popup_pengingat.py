import tkinter as tk
from datetime import datetime
from tkinter import ttk

from gui.tema import FONT, WARNA
from layanan.pengingat import kumpulkanPengingat

INTERVAL_DETIK = 15


class PopupPengingat(tk.Toplevel):
    def __init__(self, jendela, daftar):
        super().__init__(jendela, background=WARNA["kartu"])
        self.title("Pengingat")
        self.resizable(False, False)
        self.transient(jendela)

        pita = tk.Frame(self, background=WARNA["aksen"], height=6)
        pita.pack(fill="x")

        isi = ttk.Frame(self, style="Kartu.TFrame", padding=20)
        isi.pack(fill="both", expand=True)
        ttk.Label(isi, text="Pengingat untuk Anda", style="JudulKartu.TLabel").pack(anchor="w")
        for judul, pesan in daftar:
            ttk.Label(isi, text=judul, style="KartuRedup.TLabel",
                      font=(FONT, 9, "bold")).pack(anchor="w", pady=(12, 0))
            ttk.Label(isi, text=pesan, style="Kartu.TLabel", wraplength=360,
                      justify="left").pack(anchor="w")
        ttk.Button(isi, text="Mengerti", style="Utama.TButton",
                   command=self.destroy).pack(anchor="e", pady=(18, 0))

        self.update_idletasks()
        x = jendela.winfo_rootx() + jendela.winfo_width() - self.winfo_width() - 30
        y = jendela.winfo_rooty() + jendela.winfo_height() - self.winfo_height() - 40
        self.geometry(f"+{max(x, 0)}+{max(y, 0)}")
        try:
            self.attributes("-topmost", True)
        except tk.TclError:
            pass


class PenjadwalPengingat:
    def __init__(self, jendela, intervalDetik=INTERVAL_DETIK):
        self._jendela = jendela
        self._interval = intervalDetik * 1000
        self._siswa = None
        self._sudahTampil = set()
        self._pekerjaan = None

    def mulai(self, pengguna):
        self.berhenti()
        if not hasattr(pengguna, "isNotifikasiAktif"):
            return
        self._siswa = pengguna
        self._periksa()

    def berhenti(self):
        if self._pekerjaan is not None:
            self._jendela.after_cancel(self._pekerjaan)
            self._pekerjaan = None
        self._siswa = None
        self._sudahTampil = set()

    def _periksa(self):
        if self._siswa is None:
            return
        baru = [p for p in kumpulkanPengingat(self._siswa, datetime.now())
                if p[0] not in self._sudahTampil]
        if baru:
            self._sudahTampil.update(kunci for kunci, _, _ in baru)
            PopupPengingat(self._jendela, [(judul, pesan) for _, judul, pesan in baru])
        self._pekerjaan = self._jendela.after(self._interval, self._periksa)
