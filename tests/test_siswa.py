import unittest
from datetime import datetime

from layanan import penyimpanan
from models.jadwal_pelajaran import JadwalPelajaran
from models.pengguna import Pengguna
from models.pengumuman import Pengumuman
from models.preferensi_notifikasi import PreferensiNotifikasi
from models.siswa import Siswa
from models.tugas import Tugas


class TestSiswa(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        self.budi = Siswa("S01", "Budi", "rahasia", "XII IPA 1")
        self.dewi = Siswa("S02", "Dewi", "rahasia", "XII IPA 1")

    def test_pewarisan(self):
        self.assertIsInstance(self.budi, Pengguna)
        self.assertEqual(self.budi.getKelas(), "XII IPA 1")
        self.assertTrue(self.budi.login("S01", "rahasia"))

    def test_melihatJadwal_terurut_dan_bisa_difilter(self):
        penyimpanan.tambahJadwal(JadwalPelajaran("Fisika", "Selasa", "07:00"))
        penyimpanan.tambahJadwal(JadwalPelajaran("Bahasa", "Senin", "09:00"))
        penyimpanan.tambahJadwal(JadwalPelajaran("Matematika", "Senin", "07:00"))
        mapel = [j.getNamaMapel() for j in self.budi.melihatJadwal()]
        self.assertEqual(mapel, ["Matematika", "Bahasa", "Fisika"])
        senin = [j.getNamaMapel() for j in self.budi.melihatJadwal("Senin")]
        self.assertEqual(senin, ["Matematika", "Bahasa"])
        self.assertEqual(self.budi.melihatJadwal("Rabu"), [])

    def test_melihatDaftarTugas_terurut_deadline(self):
        penyimpanan.tambahTugas(Tugas("B", datetime(2026, 12, 30)))
        penyimpanan.tambahTugas(Tugas("A", datetime(2026, 12, 20)))
        judul = [t.getJudulTugas() for t in self.budi.melihatDaftarTugas()]
        self.assertEqual(judul, ["A", "B"])

    def test_tanda_selesai_hanya_berlaku_untuk_siswa_itu(self):
        tugas = Tugas("A", datetime(2026, 12, 20))
        penyimpanan.tambahTugas(tugas)
        self.budi.tandaiSelesai(tugas)
        self.assertTrue(self.budi.isTugasSelesai(tugas))
        self.assertFalse(self.dewi.isTugasSelesai(tugas))
        tugas.setJudulTugas("A revisi")
        self.assertTrue(self.budi.isTugasSelesai(tugas))
        self.budi.batalkanSelesai(tugas)
        self.assertFalse(self.budi.isTugasSelesai(tugas))

    def test_siswa_tidak_dapat_mengelola_data_kelas(self):
        for nama in ("mengelolaTugasKelas", "mengelolaJadwalKelas",
                     "membuatPengumuman", "mencatatPembayaranKas"):
            self.assertFalse(hasattr(self.budi, nama))

    def test_melihatPengumuman_umum_dan_khusus(self):
        penyimpanan.tambahPengumuman(Pengumuman("Umum", "isi"))
        penyimpanan.tambahPengumuman(Pengumuman("Peringatan", "untuk Budi", self.budi))
        penyimpanan.tambahPengumuman(Pengumuman("Peringatan", "untuk Dewi", self.dewi))
        isiBudi = [p.getIsi() for p in self.budi.melihatPengumuman()]
        self.assertEqual(isiBudi, ["untuk Budi", "isi"])
        isiDewi = [p.getIsi() for p in self.dewi.melihatPengumuman()]
        self.assertEqual(isiDewi, ["untuk Dewi", "isi"])

    def test_preferensi_default_dan_diatur(self):
        self.assertEqual(self.budi.getWaktuAlarmMenit(), 15)
        self.assertTrue(self.budi.isNotifikasiAktif())
        self.assertIsNone(self.budi.getPreferensi())
        self.budi.mengaturNotifikasi(PreferensiNotifikasi(45, False))
        self.assertEqual(self.budi.getWaktuAlarmMenit(), 45)
        self.assertFalse(self.budi.isNotifikasiAktif())

    def test_menu_siswa(self):
        self.assertEqual(self.budi.tampilkanMenu()[0], "Jadwal Pelajaran")
        self.assertIn("Pengaturan Notifikasi", self.budi.tampilkanMenu())


if __name__ == "__main__":
    unittest.main()
