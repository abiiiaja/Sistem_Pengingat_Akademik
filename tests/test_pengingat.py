import unittest
from datetime import datetime

from layanan import penyimpanan
from layanan.pengingat import kumpulkanPengingat
from models.bendahara import Bendahara
from models.jadwal_pelajaran import JadwalPelajaran
from models.pengurus_kelas import PengurusKelas
from models.preferensi_notifikasi import PreferensiNotifikasi
from models.siswa import Siswa
from models.tugas import Tugas

SENIN_0645 = datetime(2026, 12, 21, 6, 45)


class TestPengingat(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        self.ani = PengurusKelas("P01", "Ani", "rahasia", "Ketua")
        self.citra = Bendahara("B01", "Citra", "rahasia")
        self.budi = Siswa("S01", "Budi", "rahasia", "XII")
        self.ani.mengelolaJadwalKelas(JadwalPelajaran("Matematika", "Senin", "07:00"))

    def jenis(self, siswa, sekarang):
        return [judul for _, judul, _ in kumpulkanPengingat(siswa, sekarang)]

    def test_pengingat_jadwal_dalam_jeda_alarm(self):
        self.assertEqual(self.jenis(self.budi, SENIN_0645), ["Pengingat Jadwal"])
        self.assertEqual(self.jenis(self.budi, datetime(2026, 12, 21, 6, 0)), [])

    def test_jeda_alarm_mengikuti_preferensi(self):
        self.budi.mengaturNotifikasi(PreferensiNotifikasi(60, True))
        self.assertEqual(self.jenis(self.budi, datetime(2026, 12, 21, 6, 0)), ["Pengingat Jadwal"])

    def test_notifikasi_nonaktif_tidak_mengirim_pengingat(self):
        self.budi.mengaturNotifikasi(PreferensiNotifikasi(15, False))
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", False)
        self.assertEqual(kumpulkanPengingat(self.budi, SENIN_0645), [])

    def test_alarm_deadline_tugas(self):
        tugas = Tugas("Esai", datetime(2026, 12, 21, 7, 0))
        self.ani.mengelolaTugasKelas(tugas)
        self.assertIn("Alarm Deadline Tugas", self.jenis(self.budi, SENIN_0645))
        self.budi.tandaiSelesai(tugas)
        self.assertNotIn("Alarm Deadline Tugas", self.jenis(self.budi, SENIN_0645))

    def test_tugas_lewat_deadline_tidak_diingatkan(self):
        self.ani.mengelolaTugasKelas(Tugas("Esai", datetime(2026, 12, 21, 6, 0)))
        self.assertNotIn("Alarm Deadline Tugas", self.jenis(self.budi, SENIN_0645))

    def test_pengingat_kas_hanya_untuk_yang_belum_lunas(self):
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", True)
        self.assertNotIn("Pengingat Kas", self.jenis(self.budi, SENIN_0645))
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-2", False)
        self.assertIn("Pengingat Kas", self.jenis(self.budi, SENIN_0645))

    def test_kunci_pengingat_stabil_untuk_pencegahan_duplikat(self):
        pertama = {kunci for kunci, _, _ in kumpulkanPengingat(self.budi, SENIN_0645)}
        kedua = {kunci for kunci, _, _ in kumpulkanPengingat(self.budi, SENIN_0645.replace(minute=50))}
        self.assertEqual(pertama, kedua)


if __name__ == "__main__":
    unittest.main()
