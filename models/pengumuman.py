class Pengumuman:
    def __init__(self, judul, isi, targetSiswa=None):
        if not judul or not judul.strip():
            raise ValueError("Judul pengumuman wajib diisi")
        if not isi or not isi.strip():
            raise ValueError("Isi pengumuman wajib diisi")
        self.__judul = judul.strip()
        self.__isi = isi.strip()
        self.__targetSiswa = targetSiswa

    def getJudul(self):
        return self.__judul

    def getIsi(self):
        return self.__isi

    def getTargetSiswa(self):
        return self.__targetSiswa

    def untukSiswa(self, siswa):
        return self.__targetSiswa is None or self.__targetSiswa is siswa

    def menampilkanPengumuman(self):
        if self.__targetSiswa is None:
            tujuan = "Umum"
        else:
            tujuan = f"Peringatan untuk {self.__targetSiswa.getNama()}"
        return f"[{tujuan}] {self.__judul}\n{self.__isi}"
