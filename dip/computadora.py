class Computadora:
    def __init__(self, dispositivo):
        self.dispositivo = dispositivo

    def iniciar(self):
        self.dispositivo.conectar()
        print("Computadora iniciada")