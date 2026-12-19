from datetime import datetime

from models.inotifikasi import INotifikasi

FORMAT_TAMPIL = "%d-%m-%Y %H:%M"


class Tugas(INotifikasi):
    def __init__(self, judulTugas, deadline, statusSelesai=False):
        self.setJudulTugas(judulTugas)
        self.setDeadline(deadline)
        self.__statusSelesai = bool(statusSelesai)

    def getJudulTugas(self):
        return self.__judulTugas

    def getDeadline(self):
        return self.__deadline

    def isStatusSelesai(self):
        return self.__statusSelesai

    def setJudulTugas(self, judulTugas):
        if not judulTugas or not judulTugas.strip():
            raise ValueError("Judul tugas wajib diisi")
        self.__judulTugas = judulTugas.strip()

    def setDeadline(self, deadline):
        if not isinstance(deadline, datetime):
            raise ValueError("Deadline harus berupa tanggal dan jam yang valid")
        self.__deadline = deadline

    def setStatusSelesai(self, statusSelesai):
        self.__statusSelesai = bool(statusSelesai)

    def menampilkanTugas(self):
        status = "Selesai" if self.__statusSelesai else "Belum selesai"
        return (f"Tugas: {self.__judulTugas}, deadline "
                f"{self.__deadline.strftime(FORMAT_TAMPIL)} ({status})")

    def mengirimPengingat(self):
        return (f"Alarm deadline: {self.__judulTugas}, batas pengumpulan "
                f"{self.__deadline.strftime(FORMAT_TAMPIL)}")

    def hitungMenitMenujuDeadline(self, sekarang):
        return (self.__deadline - sekarang).total_seconds() / 60
