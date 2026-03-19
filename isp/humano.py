from isp.trabajador import Trabajador
from isp.comedor import Comedor

class Humano(Trabajador, Comedor):
    def trabajar(self):
        print("Humano trabajando")

    def comer(self):
        print("Humano comiendo")