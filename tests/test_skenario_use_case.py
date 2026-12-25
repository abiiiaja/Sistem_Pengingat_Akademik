import unittest
from datetime import datetime

from layanan import penyimpanan
from layanan.pengingat import kumpulkanPengingat
from models.bendahara import Bendahara
from models.jadwal_pelajaran import JadwalPelajaran
from models.pengguna import Pengguna
from models.pengurus_kelas import PengurusKelas
from models.preferensi_notifikasi import PreferensiNotifikasi
from models.siswa import Siswa
from models.tugas import Tugas

SENIN_0650 = datetime(2026, 12, 21, 6, 50)


class SkenarioDasar(unittest.TestCase):
    def setUp(self):
        penyimpanan.reset()
        self.budi = Siswa("S01", "Budi", "rahasia", "XII IPA 1")
        self.dewi = Siswa("S02", "Dewi", "rahasia", "XII IPA 1")
        self.ani = PengurusKelas("P01", "Ani", "rahasia", "Sekretaris")
        self.citra = Bendahara("B01", "Citra", "rahasia")
        for pengguna in (self.budi, self.dewi, self.ani, self.citra):
            penyimpanan.tambahPengguna(pengguna)


class TestTabel52LihatJadwal(SkenarioDasar):
    def test_alur_utama_harian_dan_mingguan(self):
        self.ani.mengelolaJadwalKelas(JadwalPelajaran("Matematika", "Senin", "07:00"))
        self.ani.mengelolaJadwalKelas(JadwalPelajaran("Fisika", "Selasa", "07:00"))
        self.assertEqual(len(self.budi.melihatJadwal()), 2)
        self.assertEqual(len(self.budi.melihatJadwal("Senin")), 1)

    def test_alur_alternatif_jadwal_belum_tersedia(self):
        self.assertEqual(self.budi.melihatJadwal(), [])


class TestTabel53PengingatJadwal(SkenarioDasar):
    def setUp(self):
        super().setUp()
        self.ani.mengelolaJadwalKelas(JadwalPelajaran("Matematika", "Senin", "07:00"))

    def test_alur_utama(self):
        hasil = kumpulkanPengingat(self.budi, SENIN_0650)
        self.assertEqual([judul for _, judul, _ in hasil], ["Pengingat Jadwal"])
        self.assertIn("Matematika", hasil[0][2])

    def test_alur_alternatif_notifikasi_nonaktif(self):
        self.budi.mengaturNotifikasi(PreferensiNotifikasi(15, False))
        self.assertEqual(kumpulkanPengingat(self.budi, SENIN_0650), [])

    def test_alur_alternatif_data_jadwal_tidak_tersedia(self):
        penyimpanan.daftarJadwal.clear()
        self.assertEqual(kumpulkanPengingat(self.budi, SENIN_0650), [])


class TestTabel54MelihatDanMenandaiTugas(SkenarioDasar):
    def test_alur_utama_menampilkan_tugas_dan_deadline(self):
        self.ani.mengelolaTugasKelas(Tugas("Esai", datetime(2026, 12, 25, 23, 59)))
        tugas = self.budi.melihatDaftarTugas()
        self.assertEqual(len(tugas), 1)
        self.assertIn("25-12-2026 23:59", tugas[0].menampilkanTugas())

    def test_alur_utama_menandai_tanpa_memengaruhi_siswa_lain(self):
        tugas = Tugas("Esai", datetime(2026, 12, 25, 23, 59))
        self.ani.mengelolaTugasKelas(tugas)
        self.budi.tandaiSelesai(tugas)
        self.assertTrue(self.budi.isTugasSelesai(tugas))
        self.assertFalse(self.dewi.isTugasSelesai(tugas))

    def test_alur_alternatif_daftar_kosong(self):
        self.assertEqual(self.budi.melihatDaftarTugas(), [])


class TestTabel55AlarmDeadline(SkenarioDasar):
    def test_alur_utama(self):
        self.ani.mengelolaTugasKelas(Tugas("Esai", datetime(2026, 12, 21, 7, 0)))
        hasil = kumpulkanPengingat(self.budi, SENIN_0650)
        self.assertEqual([judul for _, judul, _ in hasil], ["Alarm Deadline Tugas"])

    def test_alur_alternatif_tidak_ada_tugas_mendekati_deadline(self):
        self.ani.mengelolaTugasKelas(Tugas("Esai", datetime(2026, 12, 30, 7, 0)))
        self.assertEqual(kumpulkanPengingat(self.budi, SENIN_0650), [])


class TestTabel56KelolaJadwalDanTugasKelas(SkenarioDasar):
    def test_alur_utama_tersimpan_dan_terlihat_siswa(self):
        jadwal = JadwalPelajaran("Kimia", "Rabu", "08:00")
        tugas = Tugas("Laporan", datetime(2026, 12, 28, 12, 0))
        self.ani.mengelolaJadwalKelas(jadwal)
        self.ani.mengelolaTugasKelas(tugas)
        self.assertIn(jadwal, self.budi.melihatJadwal())
        self.assertIn(tugas, self.dewi.melihatDaftarTugas())

    def test_alur_alternatif_data_belum_lengkap(self):
        with self.assertRaises(ValueError):
            JadwalPelajaran("", "Rabu", "08:00")
        with self.assertRaises(ValueError):
            Tugas("", datetime(2026, 12, 28))

    def test_siswa_tidak_dapat_mengubah_data_tugas(self):
        self.assertFalse(hasattr(self.budi, "mengelolaTugasKelas"))


class TestTabel57BuatPengumuman(SkenarioDasar):
    def test_alur_utama_umum_dan_khusus(self):
        self.ani.membuatPengumuman("UTS", "Senin depan")
        self.ani.memberiPeringatan(self.budi, "Kumpulkan tugas")
        self.assertEqual(len(self.budi.melihatPengumuman()), 2)
        self.assertEqual(len(self.dewi.melihatPengumuman()), 1)

    def test_alur_alternatif_judul_atau_isi_kosong(self):
        with self.assertRaises(ValueError):
            self.ani.membuatPengumuman("", "isi")
        with self.assertRaises(ValueError):
            self.ani.membuatPengumuman("judul", "")
        self.assertEqual(penyimpanan.daftarPengumuman, [])


class TestTabel58PreferensiNotifikasi(SkenarioDasar):
    def test_alur_utama(self):
        preferensi = PreferensiNotifikasi()
        preferensi.mengaturPreferensi(30, True)
        self.budi.mengaturNotifikasi(preferensi)
        self.assertEqual(self.budi.getWaktuAlarmMenit(), 30)

    def test_alur_alternatif_nilai_tidak_sesuai(self):
        preferensi = PreferensiNotifikasi()
        with self.assertRaises(ValueError):
            preferensi.mengaturPreferensi(0, True)
        self.assertEqual(preferensi.getWaktuAlarmMenit(), 15)


class TestTabel59CatatDanPantauKas(SkenarioDasar):
    def test_alur_utama(self):
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", True)
        self.citra.mencatatPembayaranKas(self.dewi, 5000, "Minggu ke-1", False)
        rekap = {s.getNama(): (b, t) for s, b, t in self.citra.memonitorKas()}
        self.assertEqual(rekap, {"Budi": (5000, 0), "Dewi": (0, 5000)})

    def test_alur_alternatif_data_belum_lengkap(self):
        with self.assertRaises(ValueError):
            self.citra.mencatatPembayaranKas(None, 5000)
        with self.assertRaises(ValueError):
            self.citra.mencatatPembayaranKas(self.budi, 0)

    def test_hanya_bendahara_yang_mencatat_kas(self):
        for pengguna in (self.budi, self.ani):
            self.assertFalse(hasattr(pengguna, "mencatatPembayaranKas"))


class TestTabel510PengingatKas(SkenarioDasar):
    def test_alur_utama_belum_lunas(self):
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", False)
        hasil = kumpulkanPengingat(self.budi, SENIN_0650)
        self.assertEqual([judul for _, judul, _ in hasil], ["Pengingat Kas"])

    def test_alur_alternatif_sudah_lunas(self):
        self.citra.mencatatPembayaranKas(self.budi, 5000, "Minggu ke-1", True)
        self.assertEqual(kumpulkanPengingat(self.budi, SENIN_0650), [])


class TestPolymorphism(SkenarioDasar):
    def test_menu_berbeda_untuk_setiap_jenis_pengguna(self):
        menu = {}
        for pengguna in penyimpanan.daftarPengguna:
            self.assertIsInstance(pengguna, Pengguna)
            menu[type(pengguna).__name__] = pengguna.tampilkanMenu()
        self.assertEqual(len({tuple(m) for m in menu.values()}), 3)


if __name__ == "__main__":
    unittest.main()
