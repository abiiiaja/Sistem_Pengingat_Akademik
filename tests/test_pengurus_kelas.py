import unittest
from datetime import datetime

from layanan import penyimpanan
from models.jadwal_pelajaran import JadwalPelajaran
from models.pengguna import Pengguna
from models.pengurus_kelas import PengurusKelas
from models.siswa import Siswa
from models.tugas import Tugas


class TestPengurusKelas(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        self.ani = PengurusKelas("P01", "Ani", "rahasia", "Sekretaris")
        self.budi = Siswa("S01", "Budi", "rahasia", "XII")

    def test_pewarisan_dan_jabatan(self):
        self.assertIsInstance(self.ani, Pengguna)
        self.assertEqual(self.ani.getJabatan(), "Sekretaris")
        with self.assertRaises(ValueError):
            PengurusKelas("P02", "Dimas", "rahasia", "Bendahara")

    def test_mengelolaJadwalKelas_menambah_tanpa_duplikat(self):
        jadwal = JadwalPelajaran("Kimia", "Rabu", "08:00")
        self.ani.mengelolaJadwalKelas(jadwal)
        jadwal.setJamMulai("09:00")
        self.ani.mengelolaJadwalKelas(jadwal)
        self.assertEqual(len(penyimpanan.daftarJadwal), 1)
        self.assertEqual(penyimpanan.daftarJadwal[0].getJamMulai(), "09:00")

    def test_pengurus_mengubah_tugas_tanpa_duplikat(self):
        tugas = Tugas("Esai", datetime(2026, 12, 25))
        self.ani.mengelolaTugasKelas(tugas)
        tugas.setJudulTugas("Esai Sejarah")
        self.ani.mengelolaTugasKelas(tugas)
        self.assertEqual(len(penyimpanan.daftarTugas), 1)
        self.assertEqual(self.budi.melihatDaftarTugas()[0].getJudulTugas(), "Esai Sejarah")

    def test_membuatPengumuman(self):
        pengumuman = self.ani.membuatPengumuman("UTS", "Senin depan")
        self.assertIsNone(pengumuman.getTargetSiswa())
        self.assertEqual(penyimpanan.daftarPengumuman, [pengumuman])

    def test_memberiPeringatan(self):
        peringatan = self.ani.memberiPeringatan(self.budi, "Kumpulkan tugas")
        self.assertIs(peringatan.getTargetSiswa(), self.budi)
        with self.assertRaises(ValueError):
            self.ani.memberiPeringatan(None, "pesan")

    def test_menu_pengurus(self):
        self.assertEqual(self.ani.tampilkanMenu()[0], "Kelola Jadwal")


if __name__ == "__main__":
    unittest.main()
