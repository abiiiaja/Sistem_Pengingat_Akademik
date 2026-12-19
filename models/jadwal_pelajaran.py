import re
from datetime import timedelta

from models.inotifikasi import INotifikasi

HARI = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")
POLA_JAM = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


class JadwalPelajaran(INotifikasi):
    def __init__(self, namaMapel, hari, jamMulai):
        self.setNamaMapel(namaMapel)
        self.setHari(hari)
        self.setJamMulai(jamMulai)

    def getNamaMapel(self):
        return self.__namaMapel

    def getHari(self):
        return self.__hari

    def getJamMulai(self):
        return self.__jamMulai

    def setNamaMapel(self, namaMapel):
        if not namaMapel or not namaMapel.strip():
            raise ValueError("Nama mata pelajaran wajib diisi")
        self.__namaMapel = namaMapel.strip()

    def setHari(self, hari):
        if hari not in HARI:
            raise ValueError("Hari harus salah satu dari Senin sampai Minggu")
        self.__hari = hari

    def setJamMulai(self, jamMulai):
        if not jamMulai or not POLA_JAM.match(jamMulai.strip()):
            raise ValueError("Jam mulai harus berformat HH:MM, contoh 07:30")
        self.__jamMulai = jamMulai.strip()

    def menampilkanJadwal(self):
        return f"{self.__hari}, {self.__jamMulai} - {self.__namaMapel}"

    def mengirimPengingat(self):
        return (f"Pengingat: {self.__namaMapel}, "
                f"{self.__hari} pukul {self.__jamMulai}")

    def hitungMenitMenujuMulai(self, sekarang):
        jam, menit = map(int, self.__jamMulai.split(":"))
        for selisihHari in (0, 1):
            tanggal = sekarang + timedelta(days=selisihHari)
            if HARI[tanggal.weekday()] != self.__hari:
                continue
            mulai = tanggal.replace(hour=jam, minute=menit, second=0, microsecond=0)
            sisa = (mulai - sekarang).total_seconds() / 60
            if sisa >= 0:
                return sisa
        return None
