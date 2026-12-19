import unittest

from models.inotifikasi import INotifikasi


class TestINotifikasi(unittest.TestCase):
    def test_interface_tidak_bisa_diinstansiasi(self):
        with self.assertRaises(TypeError):
            INotifikasi()

    def test_implementasi_wajib_menyediakan_mengirimPengingat(self):
        class Kosong(INotifikasi):
            pass

        with self.assertRaises(TypeError):
            Kosong()

        class Lengkap(INotifikasi):
            def mengirimPengingat(self):
                return "ok"

        self.assertEqual(Lengkap().mengirimPengingat(), "ok")


if __name__ == "__main__":
    unittest.main()
