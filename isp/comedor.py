from abc import ABC, abstractmethod

class Comedor(ABC):
    @abstractmethod
    def comer(self):
        pass