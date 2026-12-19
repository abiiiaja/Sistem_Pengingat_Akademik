import unittest

from models.preferensi_notifikasi import PreferensiNotifikasi


class TestPreferensiNotifikasi(unittest.TestCase):
    def test_nilai_awal(self):
        preferensi = PreferensiNotifikasi()
        self.assertEqual(preferensi.getWaktuAlarmMenit(), 15)
        self.assertTrue(preferensi.isStatusAktif())

    def test_mengaturPreferensi(self):
        preferensi = PreferensiNotifikasi()
        preferensi.mengaturPreferensi(30, False)
        self.assertEqual(preferensi.getWaktuAlarmMenit(), 30)
        self.assertFalse(preferensi.isStatusAktif())

    def test_nilai_tidak_valid_ditolak(self):
        preferensi = PreferensiNotifikasi()
        for nilai in (0, -5, 1441, "10", 2.5, True):
            with self.assertRaises(ValueError):
                preferensi.mengaturPreferensi(nilai, True)
        self.assertEqual(preferensi.getWaktuAlarmMenit(), 15)


if __name__ == "__main__":
    unittest.main()
