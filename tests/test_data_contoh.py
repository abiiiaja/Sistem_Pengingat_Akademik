import unittest
from datetime import datetime

from layanan import penyimpanan
from layanan.data_contoh import AKUN_CONTOH, PASSWORD_CONTOH, muatDataContoh
from models.bendahara import Bendahara
from models.pengurus_kelas import PengurusKelas
from models.siswa import Siswa


class TestDataContoh(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        muatDataContoh(datetime(2026, 12, 21, 6, 50))

    def test_semua_akun_contoh_dapat_login(self):
        for idAkun, nama, _ in AKUN_CONTOH:
            pengguna = penyimpanan.autentikasi(idAkun, PASSWORD_CONTOH)
            self.assertIsNotNone(pengguna)
            self.assertEqual(pengguna.getNama(), nama)

    def test_tiga_aktor_tersedia(self):
        self.assertEqual(len(penyimpanan.cariSemua(Siswa)), 3)
        self.assertEqual(len(penyimpanan.cariSemua(PengurusKelas)), 2)
        self.assertEqual(len(penyimpanan.cariSemua(Bendahara)), 1)

    def test_data_kelas_terisi(self):
        self.assertGreaterEqual(len(penyimpanan.daftarJadwal), 6)
        self.assertGreaterEqual(len(penyimpanan.daftarTugas), 3)
        self.assertEqual(len(penyimpanan.daftarPengumuman), 2)

    def test_data_kas_terisi(self):
        budi = penyimpanan.cariPengguna("S01")
        self.assertEqual(len(budi.getDaftarKas()), 2)


if __name__ == "__main__":
    unittest.main()
