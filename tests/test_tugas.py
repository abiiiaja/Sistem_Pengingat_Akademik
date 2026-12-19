import unittest
from datetime import datetime

from models.inotifikasi import INotifikasi
from models.tugas import Tugas


class TestTugas(unittest.TestCase):
    def setUp(self):
        self.tugas = Tugas("Laporan Fisika", datetime(2026, 12, 25, 23, 59))

    def test_nilai_awal(self):
        self.assertIsInstance(self.tugas, INotifikasi)
        self.assertFalse(self.tugas.isStatusSelesai())

    def test_menampilkanTugas_dan_pengingat(self):
        self.assertIn("Laporan Fisika", self.tugas.menampilkanTugas())
        self.assertIn("25-12-2026 23:59", self.tugas.menampilkanTugas())
        self.assertIn("Belum selesai", self.tugas.menampilkanTugas())
        self.assertEqual(self.tugas.mengirimPengingat(),
                         "Alarm deadline: Laporan Fisika, batas pengumpulan 25-12-2026 23:59")

    def test_status_selesai(self):
        self.tugas.setStatusSelesai(True)
        self.assertTrue(self.tugas.isStatusSelesai())
        self.assertIn("Selesai", self.tugas.menampilkanTugas())

    def test_data_tidak_valid_ditolak(self):
        with self.assertRaises(ValueError):
            Tugas("  ", datetime(2026, 12, 25))
        with self.assertRaises(ValueError):
            Tugas("Judul", "25-12-2026")

    def test_hitungMenitMenujuDeadline(self):
        sekarang = datetime(2026, 12, 25, 23, 29)
        self.assertEqual(self.tugas.hitungMenitMenujuDeadline(sekarang), 30)


if __name__ == "__main__":
    unittest.main()
