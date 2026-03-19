from lsp.ave_voladora import AveVoladora
from lsp.pinguino import Pinguino

from isp.humano import Humano
from isp.robot import Robot

from dip.teclado import Teclado
from dip.mouse import Mouse
from dip.computadora import Computadora


print("=== LSP ===")
ave = AveVoladora()
ave.comer()
ave.volar()

pinguino = Pinguino()
pinguino.comer()
pinguino.nadar()


print("\n=== ISP ===")
humano = Humano()
humano.trabajar()
humano.comer()

robot = Robot()
robot.trabajar()


print("\n=== DIP ===")
teclado = Teclado()
pc1 = Computadora(teclado)
pc1.iniciar()

mouse = Mouse()
pc2 = Computadora(mouse)
pc2.iniciar()