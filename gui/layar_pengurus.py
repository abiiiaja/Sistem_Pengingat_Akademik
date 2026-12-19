import tkinter as tk
from datetime import datetime
from tkinter import ttk

from gui.komponen import (buatJudul, buatTabel, indeksTerpilih, isiTabel,
                          tampilkanInfo, tampilkanPeringatan)
from gui.tema import FONT, WARNA
from layanan import penyimpanan
from models.jadwal_pelajaran import HARI, JadwalPelajaran
from models.siswa import Siswa
from models.tugas import FORMAT_TAMPIL, Tugas


class LayarDasarPengurus(ttk.Frame):
    def __init__(self, induk, aplikasi, judul, keterangan):
        super().__init__(induk, style="Latar.TFrame", padding=24)
        self._pengurus = aplikasi.pengguna
        buatJudul(self, judul, keterangan).pack(anchor="w", pady=(0, 14))

    def _buatKartu(self):
        kartu = ttk.Frame(self, style="Kartu.TFrame", padding=16)
        kartu.pack(fill="x", pady=(0, 12))
        return kartu

    def _buatAksi(self, kartu):
        aksi = ttk.Frame(kartu, style="Kartu.TFrame")
        aksi.grid(row=2, column=0, columnspan=6, sticky="w", pady=(14, 0))
        ttk.Button(aksi, text="Simpan", style="Utama.TButton",
                   command=self._simpan).pack(side="left", padx=(0, 8))
        ttk.Button(aksi, text="Form Baru", style="Sekunder.TButton",
                   command=self._kosongkanForm).pack(side="left")

    def _buatKolom(self, kartu, kolom, judul):
        ttk.Label(kartu, text=judul, style="Kartu.TLabel").grid(row=0, column=kolom, sticky="w")


class LayarKelolaJadwal(LayarDasarPengurus):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Kelola Jadwal",
                         "Tambah jadwal baru atau pilih baris untuk mengubahnya")
        self._terpilih = None
        self._daftar = []
        self._mapel = tk.StringVar()
        self._hari = tk.StringVar(value=HARI[0])
        self._jam = tk.StringVar()

        kartu = self._buatKartu()
        self._buatKolom(kartu, 0, "Mata pelajaran")
        self._buatKolom(kartu, 1, "Hari")
        self._buatKolom(kartu, 2, "Jam mulai (HH:MM)")
        ttk.Entry(kartu, textvariable=self._mapel, width=28).grid(row=1, column=0, padx=(0, 12), pady=(4, 0))
        ttk.Combobox(kartu, values=HARI, textvariable=self._hari, state="readonly",
                     width=12).grid(row=1, column=1, padx=(0, 12), pady=(4, 0))
        ttk.Entry(kartu, textvariable=self._jam, width=12).grid(row=1, column=2, padx=(0, 12), pady=(4, 0))
        self._buatAksi(kartu)

        bingkai, self._tabel = buatTabel(
            self, [("hari", "Hari", 140), ("jam", "Jam Mulai", 120), ("mapel", "Mata Pelajaran", 360)])
        bingkai.pack(fill="both", expand=True)
        self._tabel.bind("<<TreeviewSelect>>", self._pilih)
        self._muat()

    def _muat(self):
        self._daftar = sorted(penyimpanan.daftarJadwal,
                              key=lambda j: (HARI.index(j.getHari()), j.getJamMulai()))
        isiTabel(self._tabel, [(j.getHari(), j.getJamMulai(), j.getNamaMapel()) for j in self._daftar])

    def _kosongkanForm(self):
        self._terpilih = None
        self._mapel.set("")
        self._jam.set("")
        self._hari.set(HARI[0])
        self._tabel.selection_remove(self._tabel.selection())

    def _pilih(self, _):
        indeks = indeksTerpilih(self._tabel)
        if indeks is None:
            return
        self._terpilih = self._daftar[indeks]
        self._mapel.set(self._terpilih.getNamaMapel())
        self._hari.set(self._terpilih.getHari())
        self._jam.set(self._terpilih.getJamMulai())

    def _simpan(self):
        try:
            baru = JadwalPelajaran(self._mapel.get(), self._hari.get(), self._jam.get())
        except ValueError as galat:
            tampilkanPeringatan(str(galat))
            return
        jadwal = self._terpilih or baru
        if self._terpilih is not None:
            jadwal.setNamaMapel(baru.getNamaMapel())
            jadwal.setHari(baru.getHari())
            jadwal.setJamMulai(baru.getJamMulai())
        self._pengurus.mengelolaJadwalKelas(jadwal)
        self._kosongkanForm()
        self._muat()
        tampilkanInfo("Jadwal tersimpan.")


class LayarKelolaTugas(LayarDasarPengurus):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Kelola Tugas",
                         "Tambah tugas kelas, ubah deadline, dan tandai status. Hanya Pengurus Kelas yang dapat mengubah status.")
        self._terpilih = None
        self._daftar = []
        self._judul = tk.StringVar()
        self._tanggal = tk.StringVar()
        self._jam = tk.StringVar(value="23:59")
        self._selesai = tk.BooleanVar(value=False)

        kartu = self._buatKartu()
        self._buatKolom(kartu, 0, "Judul tugas")
        self._buatKolom(kartu, 1, "Tanggal (DD-MM-YYYY)")
        self._buatKolom(kartu, 2, "Jam (HH:MM)")
        ttk.Entry(kartu, textvariable=self._judul, width=26).grid(row=1, column=0, padx=(0, 12), pady=(4, 0))
        ttk.Entry(kartu, textvariable=self._tanggal, width=16).grid(row=1, column=1, padx=(0, 12), pady=(4, 0))
        ttk.Entry(kartu, textvariable=self._jam, width=8).grid(row=1, column=2, padx=(0, 12), pady=(4, 0))
        ttk.Checkbutton(kartu, text="Sudah selesai", variable=self._selesai,
                        style="Kartu.TCheckbutton").grid(row=1, column=3, padx=(0, 12), pady=(4, 0))
        self._buatAksi(kartu)

        bingkai, self._tabel = buatTabel(
            self, [("judul", "Judul Tugas", 320), ("deadline", "Deadline", 170), ("status", "Status", 130)])
        bingkai.pack(fill="both", expand=True)
        self._tabel.bind("<<TreeviewSelect>>", self._pilih)
        self._kosongkanForm()
        self._muat()

    def _muat(self):
        self._daftar = sorted(penyimpanan.daftarTugas, key=lambda t: t.getDeadline())
        isiTabel(self._tabel, [
            (t.getJudulTugas(), t.getDeadline().strftime(FORMAT_TAMPIL),
             "Selesai" if t.isStatusSelesai() else "Belum selesai") for t in self._daftar])

    def _kosongkanForm(self):
        self._terpilih = None
        self._judul.set("")
        self._tanggal.set(datetime.now().strftime("%d-%m-%Y"))
        self._jam.set("23:59")
        self._selesai.set(False)
        self._tabel.selection_remove(self._tabel.selection())

    def _pilih(self, _):
        indeks = indeksTerpilih(self._tabel)
        if indeks is None:
            return
        self._terpilih = self._daftar[indeks]
        deadline = self._terpilih.getDeadline()
        self._judul.set(self._terpilih.getJudulTugas())
        self._tanggal.set(deadline.strftime("%d-%m-%Y"))
        self._jam.set(deadline.strftime("%H:%M"))
        self._selesai.set(self._terpilih.isStatusSelesai())

    def _bacaDeadline(self):
        try:
            return datetime.strptime(f"{self._tanggal.get().strip()} {self._jam.get().strip()}",
                                     FORMAT_TAMPIL)
        except ValueError:
            raise ValueError("Format deadline harus DD-MM-YYYY dan HH:MM, contoh 25-12-2026 23:59")

    def _simpan(self):
        try:
            baru = Tugas(self._judul.get(), self._bacaDeadline(), self._selesai.get())
        except ValueError as galat:
            tampilkanPeringatan(str(galat))
            return
        tugas = self._terpilih or baru
        if self._terpilih is not None:
            tugas.setJudulTugas(baru.getJudulTugas())
            tugas.setDeadline(baru.getDeadline())
            tugas.setStatusSelesai(baru.isStatusSelesai())
        self._pengurus.mengelolaTugasKelas(tugas)
        self._kosongkanForm()
        self._muat()
        tampilkanInfo("Tugas tersimpan.")


class LayarBuatPengumuman(LayarDasarPengurus):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Buat Pengumuman",
                         "Pengumuman umum akan tampil untuk seluruh siswa")
        self._judul = tk.StringVar()

        kartu = self._buatKartu()
        self._buatKolom(kartu, 0, "Judul")
        ttk.Entry(kartu, textvariable=self._judul, width=60).grid(row=1, column=0, sticky="w", pady=(4, 10))
        ttk.Label(kartu, text="Isi pengumuman", style="Kartu.TLabel").grid(row=2, column=0, sticky="w")
        self._isi = tk.Text(kartu, height=4, width=70, font=(FONT, 10), relief="solid",
                            borderwidth=1, highlightthickness=0)
        self._isi.grid(row=3, column=0, sticky="w", pady=(4, 10))
        ttk.Button(kartu, text="Kirim Pengumuman", style="Utama.TButton",
                   command=self._kirim).grid(row=4, column=0, sticky="w")

        bingkai, self._tabel = buatTabel(
            self, [("tujuan", "Tujuan", 190), ("judul", "Judul", 200), ("isi", "Isi", 380)], tinggi=7)
        bingkai.pack(fill="both", expand=True)
        self._muat()

    def _muat(self):
        baris = []
        for p in reversed(penyimpanan.daftarPengumuman):
            target = p.getTargetSiswa()
            tujuan = "Semua siswa" if target is None else f"Khusus {target.getNama()}"
            baris.append((tujuan, p.getJudul(), p.getIsi().replace("\n", " ")))
        isiTabel(self._tabel, baris)

    def _kirim(self):
        try:
            self._pengurus.membuatPengumuman(self._judul.get(), self._isi.get("1.0", "end"))
        except ValueError as galat:
            tampilkanPeringatan(str(galat))
            return
        self._judul.set("")
        self._isi.delete("1.0", "end")
        self._muat()
        tampilkanInfo("Pengumuman terkirim.")


class LayarBeriPeringatan(LayarDasarPengurus):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Beri Peringatan",
                         "Kirim peringatan kepada siswa tertentu")
        self._siswa = penyimpanan.cariSemua(Siswa)
        self._label = {f"{s.getIdPengguna()} - {s.getNama()}": s for s in self._siswa}
        self._pilihan = tk.StringVar()

        kartu = self._buatKartu()
        self._buatKolom(kartu, 0, "Siswa")
        ttk.Combobox(kartu, values=list(self._label), textvariable=self._pilihan,
                     state="readonly", width=30).grid(row=1, column=0, sticky="w", pady=(4, 10))
        ttk.Label(kartu, text="Pesan peringatan", style="Kartu.TLabel").grid(row=2, column=0, sticky="w")
        self._pesan = tk.Text(kartu, height=4, width=70, font=(FONT, 10), relief="solid",
                              borderwidth=1, highlightthickness=0)
        self._pesan.grid(row=3, column=0, sticky="w", pady=(4, 10))
        ttk.Button(kartu, text="Kirim Peringatan", style="Utama.TButton",
                   command=self._kirim).grid(row=4, column=0, sticky="w")

        bingkai, self._tabel = buatTabel(
            self, [("siswa", "Siswa", 190), ("pesan", "Pesan", 580)], tinggi=7)
        bingkai.pack(fill="both", expand=True)
        self._muat()

    def _muat(self):
        isiTabel(self._tabel, [
            (p.getTargetSiswa().getNama(), p.getIsi().replace("\n", " "))
            for p in reversed(penyimpanan.daftarPengumuman) if p.getTargetSiswa() is not None])

    def _kirim(self):
        siswa = self._label.get(self._pilihan.get())
        try:
            self._pengurus.memberiPeringatan(siswa, self._pesan.get("1.0", "end"))
        except ValueError as galat:
            tampilkanPeringatan(str(galat))
            return
        self._pesan.delete("1.0", "end")
        self._muat()
        tampilkanInfo("Peringatan terkirim.")
