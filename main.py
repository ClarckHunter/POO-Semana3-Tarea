from vehiculo import Vehiculo
from helicoptero import Helicoptero
from moto import Moto

helicoptero:Helicoptero = Helicoptero("si", "AT21", "Doble", 3)
moto:Moto = Moto("No", "ETT66", 1500, 4)

vehiculos = [helicoptero, moto]

for veiculo in vehiculos:
    veiculo.desplazarse()

moto.elevar_marcha()
moto.disminuir_marcha()

helicoptero.elevarse(1000)
helicoptero.descender(500)
helicoptero.descender(600)

