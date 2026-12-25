from layanan import penyimpanan
from models.jadwal_pelajaran import HARI
from models.pengguna import Pengguna
from models.preferensi_notifikasi import ALARM_DEFAULT_MENIT


class Siswa(Pengguna):
    def __init__(self, idPengguna, nama, password, kelas):
        super().__init__(idPengguna, nama, password)
        self.__kelas = kelas
        self.__preferensi = None
        self.__daftarKas = []
        self.__tugasSelesai = set()

    def getKelas(self):
        return self.__kelas

    def getPreferensi(self):
        return self.__preferensi

    def getWaktuAlarmMenit(self):
        if self.__preferensi is None:
            return ALARM_DEFAULT_MENIT
        return self.__preferensi.getWaktuAlarmMenit()

    def isNotifikasiAktif(self):
        return self.__preferensi is None or self.__preferensi.isStatusAktif()

    def tambahKas(self, pembayaran):
        self.__daftarKas.append(pembayaran)

    def getDaftarKas(self):
        return list(self.__daftarKas)

    def melihatJadwal(self, hari=None):
        jadwal = penyimpanan.daftarJadwal
        if hari is not None:
            jadwal = [j for j in jadwal if j.getHari() == hari]
        return sorted(jadwal, key=lambda j: (HARI.index(j.getHari()), j.getJamMulai()))

    def melihatDaftarTugas(self):
        return sorted(penyimpanan.daftarTugas, key=lambda t: t.getDeadline())

    def tandaiSelesai(self, tugas):
        self.__tugasSelesai.add(tugas)

    def batalkanSelesai(self, tugas):
        self.__tugasSelesai.discard(tugas)

    def isTugasSelesai(self, tugas):
        return tugas in self.__tugasSelesai

    def melihatPengumuman(self):
        daftar = [p for p in penyimpanan.daftarPengumuman if p.untukSiswa(self)]
        return list(reversed(daftar))

    def mengaturNotifikasi(self, preferensi):
        self.__preferensi = preferensi

    def tampilkanMenu(self):
        return ["Jadwal Pelajaran", "Daftar Tugas", "Pengumuman", "Kas Saya",
                "Pengingat", "Pengaturan Notifikasi"]
