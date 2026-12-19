import unittest

from models.pengguna import Pengguna


class PenggunaUji(Pengguna):
    def tampilkanMenu(self):
        return ["Uji"]


class TestPengguna(unittest.TestCase):
    def test_abstract_tidak_bisa_diinstansiasi(self):
        with self.assertRaises(TypeError):
            Pengguna("U1", "Uji", "rahasia")

    def test_login_berhasil_dan_gagal(self):
        pengguna = PenggunaUji("U1", "Uji", "rahasia")
        self.assertTrue(pengguna.login("U1", "rahasia"))
        self.assertFalse(pengguna.login("U1", "salah"))
        self.assertFalse(pengguna.login("U2", "rahasia"))

    def test_getter(self):
        pengguna = PenggunaUji("U1", "Uji", "rahasia")
        self.assertEqual(pengguna.getIdPengguna(), "U1")
        self.assertEqual(pengguna.getNama(), "Uji")

    def test_atribut_private_tidak_bisa_diakses_langsung(self):
        pengguna = PenggunaUji("U1", "Uji", "rahasia")
        self.assertFalse(hasattr(pengguna, "password"))
        self.assertFalse(hasattr(pengguna, "__password"))


if __name__ == "__main__":
    unittest.main()
