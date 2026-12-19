import unittest

from models.pengumuman import Pengumuman


class SiswaPalsu:
    def __init__(self, nama):
        self.nama = nama

    def getNama(self):
        return self.nama


class TestPengumuman(unittest.TestCase):
    def test_pengumuman_umum(self):
        umum = Pengumuman("UTS", "Dimulai Senin")
        self.assertIsNone(umum.getTargetSiswa())
        self.assertTrue(umum.untukSiswa(SiswaPalsu("Budi")))
        self.assertEqual(umum.menampilkanPengumuman(), "[Umum] UTS\nDimulai Senin")

    def test_peringatan_khusus(self):
        budi, dewi = SiswaPalsu("Budi"), SiswaPalsu("Dewi")
        peringatan = Pengumuman("Peringatan", "Kumpulkan tugas", budi)
        self.assertTrue(peringatan.untukSiswa(budi))
        self.assertFalse(peringatan.untukSiswa(dewi))
        self.assertIn("Peringatan untuk Budi", peringatan.menampilkanPengumuman())

    def test_judul_dan_isi_wajib_diisi(self):
        with self.assertRaises(ValueError):
            Pengumuman("", "isi")
        with self.assertRaises(ValueError):
            Pengumuman("judul", "   ")


if __name__ == "__main__":
    unittest.main()
