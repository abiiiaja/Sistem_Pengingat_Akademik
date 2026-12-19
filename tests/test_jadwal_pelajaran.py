import unittest
from datetime import datetime

from models.inotifikasi import INotifikasi
from models.jadwal_pelajaran import JadwalPelajaran


class TestJadwalPelajaran(unittest.TestCase):
    def setUp(self):
        self.jadwal = JadwalPelajaran("Matematika", "Senin", "07:00")

    def test_implementasi_inotifikasi(self):
        self.assertIsInstance(self.jadwal, INotifikasi)

    def test_menampilkanJadwal_dan_pengingat(self):
        self.assertEqual(self.jadwal.menampilkanJadwal(), "Senin, 07:00 - Matematika")
        self.assertEqual(self.jadwal.mengirimPengingat(), "Pengingat: Matematika, Senin pukul 07:00")

    def test_data_tidak_valid_ditolak(self):
        with self.assertRaises(ValueError):
            JadwalPelajaran("", "Senin", "07:00")
        with self.assertRaises(ValueError):
            JadwalPelajaran("Fisika", "Hari", "07:00")
        with self.assertRaises(ValueError):
            JadwalPelajaran("Fisika", "Senin", "7.00")
        with self.assertRaises(ValueError):
            JadwalPelajaran("Fisika", "Senin", "25:00")

    def test_setter_mengubah_data(self):
        self.jadwal.setNamaMapel("Fisika")
        self.jadwal.setHari("Selasa")
        self.jadwal.setJamMulai("08:30")
        self.assertEqual(self.jadwal.menampilkanJadwal(), "Selasa, 08:30 - Fisika")

    def test_hitungMenitMenujuMulai(self):
        senin = datetime(2026, 12, 21, 6, 30)
        self.assertEqual(self.jadwal.hitungMenitMenujuMulai(senin), 30)
        self.assertIsNone(self.jadwal.hitungMenitMenujuMulai(datetime(2026, 12, 21, 7, 30)))
        self.assertIsNone(self.jadwal.hitungMenitMenujuMulai(datetime(2026, 12, 22, 6, 30)))

    def test_hitungMenitMenujuMulai_lewat_tengah_malam(self):
        jadwal = JadwalPelajaran("Pagi", "Selasa", "00:10")
        minggu_malam = datetime(2026, 12, 21, 23, 50)
        self.assertEqual(jadwal.hitungMenitMenujuMulai(minggu_malam), 20)


if __name__ == "__main__":
    unittest.main()
