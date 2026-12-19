from layanan import penyimpanan
from models.pengguna import Pengguna
from models.pengumuman import Pengumuman

JABATAN = ("Ketua", "Sekretaris")


class PengurusKelas(Pengguna):
    def __init__(self, idPengguna, nama, password, jabatan):
        super().__init__(idPengguna, nama, password)
        if jabatan not in JABATAN:
            raise ValueError("Jabatan harus Ketua atau Sekretaris")
        self.__jabatan = jabatan

    def getJabatan(self):
        return self.__jabatan

    def mengelolaJadwalKelas(self, jadwal):
        penyimpanan.tambahJadwal(jadwal)

    def mengelolaTugasKelas(self, tugas):
        penyimpanan.tambahTugas(tugas)

    def membuatPengumuman(self, judul, isi):
        pengumuman = Pengumuman(judul, isi)
        penyimpanan.tambahPengumuman(pengumuman)
        return pengumuman

    def memberiPeringatan(self, siswa, pesan):
        if siswa is None:
            raise ValueError("Pilih siswa tujuan peringatan")
        pengumuman = Pengumuman("Peringatan", pesan, siswa)
        penyimpanan.tambahPengumuman(pengumuman)
        return pengumuman

    def tampilkanMenu(self):
        return ["Kelola Jadwal", "Kelola Tugas", "Buat Pengumuman", "Beri Peringatan"]
