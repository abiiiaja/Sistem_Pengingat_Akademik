from gui.layar_bendahara import LayarCatatKas, LayarPantauKas
from gui.layar_pengurus import (LayarBeriPeringatan, LayarBuatPengumuman,
                                LayarKelolaJadwal, LayarKelolaTugas)
from gui.layar_siswa import (LayarJadwal, LayarKasSaya, LayarPengingat,
                             LayarPengumuman, LayarPreferensi, LayarTugas)

LAYAR = {
    "Jadwal Pelajaran": LayarJadwal,
    "Daftar Tugas": LayarTugas,
    "Pengumuman": LayarPengumuman,
    "Kas Saya": LayarKasSaya,
    "Pengingat": LayarPengingat,
    "Pengaturan Notifikasi": LayarPreferensi,
    "Kelola Jadwal": LayarKelolaJadwal,
    "Kelola Tugas": LayarKelolaTugas,
    "Buat Pengumuman": LayarBuatPengumuman,
    "Beri Peringatan": LayarBeriPeringatan,
    "Catat Pembayaran Kas": LayarCatatKas,
    "Pantau Kas": LayarPantauKas,
}
