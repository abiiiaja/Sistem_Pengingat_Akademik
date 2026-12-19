daftarPengguna = []
daftarJadwal = []
daftarTugas = []
daftarPengumuman = []


def reset():
    for daftar in (daftarPengguna, daftarJadwal, daftarTugas, daftarPengumuman):
        daftar.clear()


def tambahPengguna(pengguna):
    if cariPengguna(pengguna.getIdPengguna()) is not None:
        raise ValueError("ID pengguna sudah terdaftar")
    daftarPengguna.append(pengguna)


def cariPengguna(idPengguna):
    for pengguna in daftarPengguna:
        if pengguna.getIdPengguna() == idPengguna:
            return pengguna
    return None


def cariSemua(tipe):
    return [pengguna for pengguna in daftarPengguna if isinstance(pengguna, tipe)]


def autentikasi(idPengguna, password):
    pengguna = cariPengguna(idPengguna)
    if pengguna is not None and pengguna.login(idPengguna, password):
        return pengguna
    return None


def tambahJadwal(jadwal):
    if jadwal not in daftarJadwal:
        daftarJadwal.append(jadwal)


def tambahTugas(tugas):
    if tugas not in daftarTugas:
        daftarTugas.append(tugas)


def tambahPengumuman(pengumuman):
    if pengumuman not in daftarPengumuman:
        daftarPengumuman.append(pengumuman)
