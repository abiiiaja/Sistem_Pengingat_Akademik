import unittest

from models.inotifikasi import INotifikasi
from models.pembayaran_kas import PembayaranKas, formatRupiah


class TestPembayaranKas(unittest.TestCase):
    def test_formatRupiah(self):
        self.assertEqual(formatRupiah(5000), "Rp5.000")
        self.assertEqual(formatRupiah(1250000), "Rp1.250.000")

    def test_status_dan_pengingat(self):
        kas = PembayaranKas("Minggu ke-1", 5000)
        self.assertIsInstance(kas, INotifikasi)
        self.assertFalse(kas.isStatusLunas())
        self.assertEqual(kas.menampilkanStatusKas(), "Kas Minggu ke-1: Rp5.000 (Belum lunas)")
        self.assertEqual(kas.mengirimPengingat(), "Pengingat kas Minggu ke-1: Rp5.000 belum dibayar")
        kas.setStatusLunas(True)
        self.assertEqual(kas.menampilkanStatusKas(), "Kas Minggu ke-1: Rp5.000 (Lunas)")

    def test_data_tidak_valid_ditolak(self):
        for periode, nominal in (("", 5000), ("Minggu ke-1", 0), ("Minggu ke-1", -1),
                                 ("Minggu ke-1", "5000"), ("Minggu ke-1", True)):
            with self.assertRaises(ValueError):
                PembayaranKas(periode, nominal)


if __name__ == "__main__":
    unittest.main()
