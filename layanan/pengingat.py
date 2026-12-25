def kumpulkanPengingat(siswa, sekarang):
    if not siswa.isNotifikasiAktif():
        return []

    batas = siswa.getWaktuAlarmMenit()
    hari = sekarang.date()
    hasil = []

    for jadwal in siswa.melihatJadwal():
        menit = jadwal.hitungMenitMenujuMulai(sekarang)
        if menit is not None and 0 <= menit <= batas:
            hasil.append((("jadwal", id(jadwal), hari),
                          "Pengingat Jadwal", jadwal.mengirimPengingat()))

    for tugas in siswa.melihatDaftarTugas():
        if siswa.isTugasSelesai(tugas):
            continue
        menit = tugas.hitungMenitMenujuDeadline(sekarang)
        if 0 <= menit <= batas:
            hasil.append((("tugas", id(tugas)),
                          "Alarm Deadline Tugas", tugas.mengirimPengingat()))

    for pembayaran in siswa.getDaftarKas():
        if not pembayaran.isStatusLunas():
            hasil.append((("kas", id(pembayaran), hari),
                          "Pengingat Kas", pembayaran.mengirimPengingat()))

    return hasil
