from vehiculo import Vehiculo

class Helicoptero(Vehiculo):
    def __init__(self, marca: str, modelo: str, tipo_aspa: str, altura_maxima: int):
        super().__init__(marca, modelo)
        self.__tipo_aspa = tipo_aspa
        self.__altura_maxima = altura_maxima
        self.__altura_actual = 0

    def desplazarse(self):
        print("Helicoptero hacer tu tu tu tu tu tu")

    def elevarse(self, metros: int):
        altura_nueva = metros + self.__altura_actual
        if altura_nueva <= self.__altura_maxima:
            print("Altura maxima alcanzada")
            self.__altura_actual = self.__altura_maxima
            return
        self.__altura_actual = altura_nueva
        print("Altura actual ", self.__altura_actual)

    def descender(self, metros: int):
        altura_nueva = self.__altura_actual - metros
        if altura_nueva <= 0:
            print("kbooooom, chocaste")
            self.__altura_actual = 0
            return

        self.__altura_actual = altura_nueva
        print("Altura actual ", self.__altura_actual)