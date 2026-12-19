import unittest

from layanan import penyimpanan
from layanan.data_contoh import muatDataContoh

try:
    import tkinter

    from gui.aplikasi import Aplikasi
    from gui.popup_pengingat import PenjadwalPengingat, PopupPengingat

    jendela = tkinter.Tk()
    jendela.destroy()
    ADA_LAYAR = True
except Exception:
    ADA_LAYAR = False


@unittest.skipUnless(ADA_LAYAR, "tkinter atau tampilan grafis tidak tersedia")
class TestGuiSmoke(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        muatDataContoh()
        self.aplikasi = Aplikasi()
        self.penjadwal = PenjadwalPengingat(self.aplikasi)
        self.aplikasi.kaitMasuk.append(self.penjadwal.mulai)
        self.aplikasi.kaitKeluar.append(self.penjadwal.berhenti)

    def tearDown(self):
        self.aplikasi.destroy()

    def test_semua_layar_setiap_peran_dapat_dibuka(self):
        for idPengguna in ("S01", "P01", "B01"):
            pengguna = penyimpanan.cariPengguna(idPengguna)
            self.aplikasi.masuk(pengguna)
            for nama in pengguna.tampilkanMenu():
                self.aplikasi.tampilkanLayar(nama)
                self.aplikasi.update()
            self.aplikasi.keluar()

    def test_popup_pengingat_muncul_untuk_siswa(self):
        self.aplikasi.masuk(penyimpanan.cariPengguna("S01"))
        self.aplikasi.update()
        popup = [w for w in self.aplikasi.winfo_children() if isinstance(w, PopupPengingat)]
        self.assertEqual(len(popup), 1)

    def test_popup_tidak_muncul_untuk_pengurus(self):
        self.aplikasi.masuk(penyimpanan.cariPengguna("P01"))
        self.aplikasi.update()
        popup = [w for w in self.aplikasi.winfo_children() if isinstance(w, PopupPengingat)]
        self.assertEqual(popup, [])


if __name__ == "__main__":
    unittest.main()
