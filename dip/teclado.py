from dip.dispositivo_entrada import DispositivoEntrada

class Teclado(DispositivoEntrada):
    def conectar(self):
        print("Teclado conectado")