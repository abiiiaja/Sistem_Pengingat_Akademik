from abc import ABC, abstractmethod


class Pengguna(ABC):
    def __init__(self, idPengguna, nama, password):
        self.__idPengguna = idPengguna
        self.__nama = nama
        self.__password = password

    def getIdPengguna(self):
        return self.__idPengguna

    def getNama(self):
        return self.__nama

    def login(self, idPengguna, password):
        return (self.__idPengguna == idPengguna
                and self.__password == password)

    @abstractmethod
    def tampilkanMenu(self):
        pass
