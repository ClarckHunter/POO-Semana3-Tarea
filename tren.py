from vehiculo import Vehiculo

class Tren(Vehiculo):
    def __init__(self, marca: str, modelo: str, combustible: int):
        super().__init__(marca, modelo)
        self.__combustible: int = combustible

    def desplazarse(self):
        print("Tren hacer chaca chaca chaca chaca")
