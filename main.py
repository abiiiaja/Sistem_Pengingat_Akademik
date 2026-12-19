from gui.aplikasi import Aplikasi
from gui.popup_pengingat import PenjadwalPengingat
from layanan.data_contoh import muatDataContoh


def main():
    muatDataContoh()
    aplikasi = Aplikasi()
    penjadwal = PenjadwalPengingat(aplikasi)
    aplikasi.kaitMasuk.append(penjadwal.mulai)
    aplikasi.kaitKeluar.append(penjadwal.berhenti)
    aplikasi.mainloop()


if __name__ == "__main__":
    main()
