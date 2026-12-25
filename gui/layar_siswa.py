import tkinter as tk
from datetime import datetime
from tkinter import ttk

from gui.komponen import (buatJudul, buatTabel, indeksTerpilih, isiTabel,
                          tampilkanInfo, tampilkanPeringatan)
from gui.tema import FONT, WARNA
from layanan.pengingat import kumpulkanPengingat
from models.jadwal_pelajaran import HARI
from models.pembayaran_kas import formatRupiah
from models.preferensi_notifikasi import (ALARM_MAKSIMAL_MENIT,
                                          PreferensiNotifikasi)
from models.tugas import FORMAT_TAMPIL


class LayarDasarSiswa(ttk.Frame):
    def __init__(self, induk, aplikasi, judul, keterangan):
        super().__init__(induk, style="Latar.TFrame", padding=24)
        self._siswa = aplikasi.pengguna
        buatJudul(self, judul, keterangan).pack(anchor="w", pady=(0, 14))
        self._kosong = ttk.Label(self, text="", style="Ket.TLabel")


class LayarJadwal(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Jadwal Pelajaran",
                         "Lihat jadwal pelajaran harian atau mingguan")
        kontrol = ttk.Frame(self, style="Latar.TFrame")
        kontrol.pack(anchor="w", pady=(0, 10))

        self._mode = tk.StringVar(value="Mingguan")
        for teks in ("Mingguan", "Harian"):
            ttk.Radiobutton(kontrol, text=teks, value=teks, variable=self._mode,
                            style="Latar.TRadiobutton", command=self._muat).pack(side="left", padx=(0, 12))

        self._hari = tk.StringVar(value=HARI[datetime.now().weekday()])
        self._pilihHari = ttk.Combobox(kontrol, values=HARI, textvariable=self._hari,
                                       state="readonly", width=10)
        self._pilihHari.pack(side="left")
        self._pilihHari.bind("<<ComboboxSelected>>", lambda _: self._muat())

        bingkai, self._tabel = buatTabel(
            self, [("hari", "Hari", 140), ("jam", "Jam Mulai", 120), ("mapel", "Mata Pelajaran", 360)])
        bingkai.pack(fill="both", expand=True)
        self._kosong.pack(anchor="w", pady=(8, 0))
        self._muat()

    def _muat(self):
        harian = self._mode.get() == "Harian"
        self._pilihHari.configure(state="readonly" if harian else "disabled")
        jadwal = self._siswa.melihatJadwal(self._hari.get() if harian else None)
        isiTabel(self._tabel, [(j.getHari(), j.getJamMulai(), j.getNamaMapel()) for j in jadwal])
        self._kosong.config(text="" if jadwal else "Jadwal belum dimasukkan.")


class LayarTugas(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Daftar Tugas",
                         "Pilih tugas untuk menandai selesai. Tanda ini hanya berlaku untuk Anda.")
        bingkai, self._tabel = buatTabel(
            self, [("judul", "Judul Tugas", 320), ("deadline", "Deadline", 170), ("status", "Status", 130)],
            tinggi=8)
        bingkai.pack(fill="both", expand=True)
        self._kosong.pack(anchor="w", pady=(8, 0))
        ttk.Button(self, text="Tandai Selesai / Batalkan", style="Utama.TButton",
                   command=self._ubahStatus).pack(anchor="w", pady=(8, 0))
        self._daftar = []
        self._muat()

    def _muat(self):
        self._daftar = self._siswa.melihatDaftarTugas()
        isiTabel(self._tabel, [
            (t.getJudulTugas(), t.getDeadline().strftime(FORMAT_TAMPIL),
             "Selesai" if self._siswa.isTugasSelesai(t) else "Belum selesai") for t in self._daftar])
        self._kosong.config(text="" if self._daftar else "Belum ada tugas.")

    def _ubahStatus(self):
        indeks = indeksTerpilih(self._tabel)
        if indeks is None:
            tampilkanPeringatan("Pilih tugas terlebih dahulu.")
            return
        tugas = self._daftar[indeks]
        if self._siswa.isTugasSelesai(tugas):
            self._siswa.batalkanSelesai(tugas)
        else:
            self._siswa.tandaiSelesai(tugas)
        self._muat()
        self._tabel.selection_set(str(indeks))


class LayarPengumuman(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Pengumuman",
                         "Pengumuman kelas dan peringatan untuk Anda")
        teks = tk.Text(self, wrap="word", relief="flat", padx=16, pady=12,
                       background=WARNA["kartu"], font=(FONT, 10), borderwidth=0)
        teks.pack(fill="both", expand=True)
        teks.tag_configure("judul", font=(FONT, 11, "bold"), foreground=WARNA["utamaGelap"],
                           spacing1=10)

        daftar = self._siswa.melihatPengumuman()
        if not daftar:
            teks.insert("end", "Belum ada pengumuman.")
        for pengumuman in daftar:
            baris = pengumuman.menampilkanPengumuman().split("\n", 1)
            teks.insert("end", baris[0] + "\n", "judul")
            teks.insert("end", baris[1] + "\n\n")
        teks.configure(state="disabled")


class LayarKasSaya(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Kas Saya",
                         "Riwayat dan status pembayaran uang kas Anda")
        bingkai, self._tabel = buatTabel(
            self, [("periode", "Periode", 200), ("nominal", "Nominal", 160), ("status", "Status", 140)])
        bingkai.pack(fill="both", expand=True)
        self._kosong.pack(anchor="w", pady=(8, 0))

        kas = self._siswa.getDaftarKas()
        isiTabel(self._tabel, [
            (p.getPeriode(), formatRupiah(p.getNominal()),
             "Lunas" if p.isStatusLunas() else "Belum lunas") for p in kas])
        tunggakan = sum(p.getNominal() for p in kas if not p.isStatusLunas())
        if not kas:
            self._kosong.config(text="Belum ada catatan kas.")
        else:
            self._kosong.config(text=f"Total tunggakan: {formatRupiah(tunggakan)}")


class LayarPengingat(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Pengingat",
                         "Pengingat jadwal, deadline tugas, dan kas yang sedang berlaku")
        bingkai, self._tabel = buatTabel(
            self, [("jenis", "Jenis", 180), ("pesan", "Pesan", 520)], tinggi=8)
        bingkai.pack(fill="both", expand=True)
        self._kosong.pack(anchor="w", pady=(8, 0))
        ttk.Button(self, text="Segarkan", style="Sekunder.TButton",
                   command=self._muat).pack(anchor="w", pady=(8, 0))
        self._muat()

    def _muat(self):
        pengingat = kumpulkanPengingat(self._siswa, datetime.now())
        isiTabel(self._tabel, [(judul, pesan) for _, judul, pesan in pengingat])
        if pengingat:
            self._kosong.config(text="")
        elif self._siswa.isNotifikasiAktif():
            self._kosong.config(text="Tidak ada pengingat saat ini.")
        else:
            self._kosong.config(text="Notifikasi dinonaktifkan. Aktifkan di Pengaturan Notifikasi.")


class LayarPreferensi(LayarDasarSiswa):
    def __init__(self, induk, aplikasi):
        super().__init__(induk, aplikasi, "Pengaturan Notifikasi",
                         "Atur jeda alarm sebelum jadwal atau deadline, dan status notifikasi")
        kartu = ttk.Frame(self, style="Kartu.TFrame", padding=24)
        kartu.pack(anchor="w")

        ttk.Label(kartu, text="Jeda alarm (menit sebelum jadwal atau deadline)",
                  style="Kartu.TLabel").pack(anchor="w")
        self._menit = tk.StringVar(value=str(self._siswa.getWaktuAlarmMenit()))
        ttk.Spinbox(kartu, from_=1, to=ALARM_MAKSIMAL_MENIT, textvariable=self._menit,
                    width=10).pack(anchor="w", pady=(4, 14))

        self._aktif = tk.BooleanVar(value=self._siswa.isNotifikasiAktif())
        ttk.Checkbutton(kartu, text="Aktifkan notifikasi", variable=self._aktif,
                        style="Kartu.TCheckbutton").pack(anchor="w", pady=(0, 14))

        ttk.Button(kartu, text="Simpan", style="Utama.TButton",
                   command=self._simpan).pack(anchor="w")

    def _simpan(self):
        try:
            preferensi = PreferensiNotifikasi()
            preferensi.mengaturPreferensi(int(self._menit.get()), self._aktif.get())
        except ValueError:
            tampilkanPeringatan(
                f"Jeda alarm harus berupa angka bulat 1 sampai {ALARM_MAKSIMAL_MENIT} menit.")
            return
        self._siswa.mengaturNotifikasi(preferensi)
        tampilkanInfo("Preferensi notifikasi tersimpan.")
