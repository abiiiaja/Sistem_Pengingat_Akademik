from abc import ABC, abstractmethod


class INotifikasi(ABC):
    @abstractmethod
    def mengirimPengingat(self):
        pass
