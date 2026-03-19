from dip.dispositivo_entrada import DispositivoEntrada

class Mouse(DispositivoEntrada):
    def conectar(self):
        print("Mouse conectado")