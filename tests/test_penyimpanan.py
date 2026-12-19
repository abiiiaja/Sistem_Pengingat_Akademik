import unittest

from layanan import penyimpanan


class PenggunaPalsu:
    def __init__(self, idPengguna, password="rahasia"):
        self.__id = idPengguna
        self.__password = password

    def getIdPengguna(self):
        return self.__id

    def login(self, idPengguna, password):
        return self.__id == idPengguna and self.__password == password


class PenggunaLain(PenggunaPalsu):
    pass


class TestPenyimpanan(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()

    def test_tambah_dan_cari_pengguna(self):
        budi = PenggunaPalsu("S01")
        penyimpanan.tambahPengguna(budi)
        self.assertIs(penyimpanan.cariPengguna("S01"), budi)
        self.assertIsNone(penyimpanan.cariPengguna("S99"))

    def test_id_ganda_ditolak(self):
        penyimpanan.tambahPengguna(PenggunaPalsu("S01"))
        with self.assertRaises(ValueError):
            penyimpanan.tambahPengguna(PenggunaPalsu("S01"))

    def test_autentikasi(self):
        budi = PenggunaPalsu("S01")
        penyimpanan.tambahPengguna(budi)
        self.assertIs(penyimpanan.autentikasi("S01", "rahasia"), budi)
        self.assertIsNone(penyimpanan.autentikasi("S01", "salah"))
        self.assertIsNone(penyimpanan.autentikasi("S99", "rahasia"))

    def test_cariSemua_berdasarkan_tipe(self):
        penyimpanan.tambahPengguna(PenggunaPalsu("S01"))
        penyimpanan.tambahPengguna(PenggunaLain("S02"))
        self.assertEqual(len(penyimpanan.cariSemua(PenggunaPalsu)), 2)
        self.assertEqual(len(penyimpanan.cariSemua(PenggunaLain)), 1)

    def test_data_kelas_tidak_ganda(self):
        objek = object()
        penyimpanan.tambahJadwal(objek)
        penyimpanan.tambahJadwal(objek)
        penyimpanan.tambahTugas(objek)
        penyimpanan.tambahPengumuman(objek)
        self.assertEqual(len(penyimpanan.daftarJadwal), 1)
        self.assertEqual(len(penyimpanan.daftarTugas), 1)
        self.assertEqual(len(penyimpanan.daftarPengumuman), 1)

    def test_reset_mengosongkan_semua_data(self):
        penyimpanan.tambahPengguna(PenggunaPalsu("S01"))
        penyimpanan.tambahJadwal(object())
        penyimpanan.reset()
        self.assertEqual(penyimpanan.daftarPengguna, [])
        self.assertEqual(penyimpanan.daftarJadwal, [])


if __name__ == "__main__":
    unittest.main()
