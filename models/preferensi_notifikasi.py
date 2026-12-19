ALARM_DEFAULT_MENIT = 15
ALARM_MAKSIMAL_MENIT = 1440


class PreferensiNotifikasi:
    def __init__(self, waktuAlarmMenit=ALARM_DEFAULT_MENIT, statusAktif=True):
        self.__waktuAlarmMenit = ALARM_DEFAULT_MENIT
        self.__statusAktif = True
        self.mengaturPreferensi(waktuAlarmMenit, statusAktif)

    def getWaktuAlarmMenit(self):
        return self.__waktuAlarmMenit

    def isStatusAktif(self):
        return self.__statusAktif

    def mengaturPreferensi(self, menit, aktif):
        if (isinstance(menit, bool) or not isinstance(menit, int)
                or not 1 <= menit <= ALARM_MAKSIMAL_MENIT):
            raise ValueError(
                f"Jeda alarm harus berupa angka 1 sampai {ALARM_MAKSIMAL_MENIT} menit")
        self.__waktuAlarmMenit = menit
        self.__statusAktif = bool(aktif)
