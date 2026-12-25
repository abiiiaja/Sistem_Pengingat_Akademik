from datetime import datetime, timedelta

from layanan import penyimpanan
from models.bendahara import Bendahara
from models.jadwal_pelajaran import HARI, JadwalPelajaran
from models.pengumuman import Pengumuman
from models.pengurus_kelas import PengurusKelas
from models.preferensi_notifikasi import PreferensiNotifikasi
from models.siswa import Siswa
from models.tugas import Tugas

AKUN_CONTOH = [
    ("S01", "Budi", "Siswa"),
    ("S02", "Dewi", "Siswa"),
    ("S03", "Eko", "Siswa"),
    ("P01", "Ani", "Pengurus Kelas (Sekretaris)"),
    ("P02", "Dimas", "Pengurus Kelas (Ketua)"),
    ("B01", "Citra", "Bendahara"),
]
PASSWORD_CONTOH = "rahasia"


def muatDataContoh(sekarang=None):
    sekarang = sekarang or datetime.now()
    kelas = "XII IPA 1"

    budi = Siswa("S01", "Budi", PASSWORD_CONTOH, kelas)
    dewi = Siswa("S02", "Dewi", PASSWORD_CONTOH, kelas)
    eko = Siswa("S03", "Eko", PASSWORD_CONTOH, kelas)
    ani = PengurusKelas("P01", "Ani", PASSWORD_CONTOH, "Sekretaris")
    dimas = PengurusKelas("P02", "Dimas", PASSWORD_CONTOH, "Ketua")
    citra = Bendahara("B01", "Citra", PASSWORD_CONTOH)
    for pengguna in (budi, dewi, eko, ani, dimas, citra):
        penyimpanan.tambahPengguna(pengguna)

    budi.mengaturNotifikasi(PreferensiNotifikasi(15, True))
    dewi.mengaturNotifikasi(PreferensiNotifikasi(30, True))

    jadwalTetap = [
        ("Matematika", "Senin", "07:00"),
        ("Bahasa Indonesia", "Senin", "09:00"),
        ("Fisika", "Selasa", "07:00"),
        ("Kimia", "Rabu", "08:00"),
        ("Biologi", "Kamis", "07:30"),
        ("Bahasa Inggris", "Jumat", "09:00"),
    ]
    for mapel, hari, jam in jadwalTetap:
        ani.mengelolaJadwalKelas(JadwalPelajaran(mapel, hari, jam))

    segera = sekarang + timedelta(minutes=10)
    ani.mengelolaJadwalKelas(JadwalPelajaran(
        "Informatika", HARI[segera.weekday()], segera.strftime("%H:%M")))

    lusa = (sekarang + timedelta(days=2)).replace(hour=23, minute=59, second=0, microsecond=0)
    ani.mengelolaTugasKelas(Tugas("Laporan Praktikum Fisika", lusa))
    ani.mengelolaTugasKelas(Tugas("Latihan Soal Integral", sekarang + timedelta(minutes=12)))
    esai = Tugas("Esai Bahasa Indonesia", sekarang - timedelta(days=1))
    ani.mengelolaTugasKelas(esai)
    budi.tandaiSelesai(esai)

    ani.membuatPengumuman("Ujian Tengah Semester",
                          "UTS dimulai Senin depan. Harap membawa alat tulis lengkap.")
    ani.memberiPeringatan(eko, "Mohon segera mengumpulkan tugas Esai Bahasa Indonesia.")

    citra.mencatatPembayaranKas(budi, 5000, "Minggu ke-1", True)
    citra.mencatatPembayaranKas(budi, 5000, "Minggu ke-2", False)
    citra.mencatatPembayaranKas(dewi, 5000, "Minggu ke-1", True)
    citra.mencatatPembayaranKas(eko, 5000, "Minggu ke-1", False)
