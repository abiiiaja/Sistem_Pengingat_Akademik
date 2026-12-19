from models.inotifikasi import INotifikasi


def formatRupiah(nominal):
    return "Rp" + f"{nominal:,.0f}".replace(",", ".")


class PembayaranKas(INotifikasi):
    def __init__(self, periode, nominal, statusLunas=False):
        if not periode or not periode.strip():
            raise ValueError("Periode pembayaran wajib diisi")
        if isinstance(nominal, bool) or not isinstance(nominal, (int, float)) or nominal <= 0:
            raise ValueError("Nominal harus berupa angka lebih dari nol")
        self.__periode = periode.strip()
        self.__nominal = nominal
        self.__statusLunas = bool(statusLunas)

    def getPeriode(self):
        return self.__periode

    def getNominal(self):
        return self.__nominal

    def isStatusLunas(self):
        return self.__statusLunas

    def setStatusLunas(self, statusLunas):
        self.__statusLunas = bool(statusLunas)

    def menampilkanStatusKas(self):
        status = "Lunas" if self.__statusLunas else "Belum lunas"
        return f"Kas {self.__periode}: {formatRupiah(self.__nominal)} ({status})"

    def mengirimPengingat(self):
        return (f"Pengingat kas {self.__periode}: "
                f"{formatRupiah(self.__nominal)} belum dibayar")
