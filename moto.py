from vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, marca: str, modelo: str, cilindros: int, marchas_totales: int):
        super().__init__(marca, modelo)
        self.__cilindros = cilindros
        self.__marchas_totales = marchas_totales
        self.__marcha_actual = 1

    def desplazarse(self):
        print("Moto hacer brummmmmmm en carretera")

    # sube una marcha
    def elevar_marcha(self) -> None:
        if self.__marcha_actual > self.__marchas_totales:
            print("Marcha maxima")
            return
        self.__marcha_actual = + 1
        print("Marcha actual ", self.__marcha_actual)

    def disminuir_marcha(self) -> None:
        if self.__marcha_actual <= 0:
            print("Neutral")
            self.__marcha_actual = 0
            return
        self.__marcha_actual -= 1
        print("Marcha actual ", self.__marcha_actual)