from abc import ABC, abstractmethod

class DispositivoEntrada(ABC):
    @abstractmethod
    def conectar(self):
        pass