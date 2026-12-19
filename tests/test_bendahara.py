import unittest

from layanan import penyimpanan
from models.bendahara import Bendahara
from models.pengguna import Pengguna
from models.siswa import Siswa


class TestBendahara(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        self.citra = Bendahara("B01", "Citra", "rahasia")
        self.budi = Siswa("S01", "Budi", "rahasia", "XII")
        self.dewi = Siswa("S02", "Dewi", "rahasia", "XII")
        penyimpanan.tambahPengguna(self.budi)
        penyimpanan.tambahPengguna(self.dewi)

    def test_pewarisan(self):
        self.assertIsInstance(self.citra, Pengguna)
        self.assertTrue(self.citra.login("B01", "rahasia"))

    def test_mencatatPembayaranKas_periode_otomatis(self):
        pertama = self.citra.mencatatPembayaranKas(self.budi, 5000)
        kedua = self.citra.mencatatPembayaranKas(self.budi, 5000)
        self.assertEqual(pertama.getPeriode(), "Minggu ke-1")
        self.assertEqual(kedua.getPeriode(), "Minggu ke-2")
        self.assertEqual(len(self.budi.getDaftarKas()), 2)

    def test_mencatatPembayaranKas_data_tidak_lengkap(self):
        with self.assertRaises(ValueError):
            self.citra.mencatatPembayaranKas(None, 5000)
        with self.assertRaises(ValueError):
            self.citra.mencatatPembayaranKas(self.budi, 0)
        self.assertEqual(self.budi.getDaftarKas(), [])

    def test_memonitorKas_dan_melunasi(self):
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", True)
        belum = self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-2", False)
        rekap = {siswa.getNama(): (terbayar, tunggakan)
                 for siswa, terbayar, tunggakan in self.citra.memonitorKas()}
        self.assertEqual(rekap["Budi"], (5000, 5000))
        self.assertEqual(rekap["Dewi"], (0, 0))
        self.citra.melunasiPembayaran(belum)
        rekap = {siswa.getNama(): (terbayar, tunggakan)
                 for siswa, terbayar, tunggakan in self.citra.memonitorKas()}
        self.assertEqual(rekap["Budi"], (10000, 0))

    def test_menu_bendahara(self):
        self.assertEqual(self.citra.tampilkanMenu(), ["Catat Pembayaran Kas", "Pantau Kas"])


if __name__ == "__main__":
    unittest.main()
