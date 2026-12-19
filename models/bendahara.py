from layanan import penyimpanan
from models.pembayaran_kas import PembayaranKas
from models.pengguna import Pengguna
from models.siswa import Siswa


class Bendahara(Pengguna):
    def mencatatPembayaranKas(self, siswa, nominal, periode=None, lunas=True):
        if siswa is None:
            raise ValueError("Pilih siswa terlebih dahulu")
        if periode is None or not periode.strip():
            periode = f"Minggu ke-{len(siswa.getDaftarKas()) + 1}"
        pembayaran = PembayaranKas(periode, nominal, lunas)
        siswa.tambahKas(pembayaran)
        return pembayaran

    def melunasiPembayaran(self, pembayaran):
        pembayaran.setStatusLunas(True)

    def memonitorKas(self):
        rekap = []
        for siswa in penyimpanan.cariSemua(Siswa):
            kas = siswa.getDaftarKas()
            terbayar = sum(p.getNominal() for p in kas if p.isStatusLunas())
            tunggakan = sum(p.getNominal() for p in kas if not p.isStatusLunas())
            rekap.append((siswa, terbayar, tunggakan))
        return rekap

    def tampilkanMenu(self):
        return ["Catat Pembayaran Kas", "Pantau Kas"]
