from abc import ABC, abstractmethod
from datetime import datetime
import random


# ==============================
# CLASE BASE
# ==============================
class Vehiculo(ABC):

    def __init__(self, placa, propietario):
        self.placa = placa.upper()
        self.propietario = propietario
        self.activo = True
        self.historial = []
        self._generar_posicion_inicial()

    def _generar_posicion_inicial(self):
        self.latitud = round(random.uniform(14.5, 15.5), 6)
        self.longitud = round(random.uniform(-91.5, -90.0), 6)
        self.velocidad = 0

    def actualizar_posicion(self, latitud, longitud, velocidad):
        registro = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "latitud": latitud,
            "longitud": longitud,
            "velocidad": velocidad,
        }

        self.latitud = latitud
        self.longitud = longitud
        self.velocidad = velocidad
        self.historial.append(registro)

        print("\nActualizacion de posicion")
        print("Vehiculo:", self.placa)
        print("Tipo:", self.tipo())
        print("Posicion:", self.latitud, self.longitud)
        print("Velocidad:", self.velocidad, "km/h")

    def simular_movimiento(self):
        nueva_lat = round(self.latitud + random.uniform(-0.005, 0.005), 6)
        nueva_lon = round(self.longitud + random.uniform(-0.005, 0.005), 6)
        nueva_vel = round(random.uniform(self.velocidad_min(), self.velocidad_max()), 1)
        self.actualizar_posicion(nueva_lat, nueva_lon, nueva_vel)

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def velocidad_min(self):
        pass

    @abstractmethod
    def velocidad_max(self):
        pass

    @abstractmethod
    def info_especifica(self):
        pass


# ==============================
# CLASES CONCRETAS
# ==============================
class Automovil(Vehiculo):
    def __init__(self, placa, propietario, modelo, color):
        super().__init__(placa, propietario)
        self.modelo = modelo
        self.color = color

    def tipo(self):
        return "Automovil"

    def velocidad_min(self):
        return 20

    def velocidad_max(self):
        return 120

    def info_especifica(self):
        print("Modelo:", self.modelo)
        print("Color:", self.color)


class Moto(Vehiculo):
    def __init__(self, placa, propietario, cilindrada, tipo_moto):
        super().__init__(placa, propietario)
        self.cilindrada = cilindrada
        self.tipo_moto = tipo_moto

    def tipo(self):
        return "Moto"

    def velocidad_min(self):
        return 15

    def velocidad_max(self):
        return 160

    def info_especifica(self):
        print("Cilindrada:", self.cilindrada)
        print("Tipo:", self.tipo_moto)


class Camion(Vehiculo):
    def __init__(self, placa, propietario, capacidad_ton, empresa):
        super().__init__(placa, propietario)
        self.capacidad_ton = capacidad_ton
        self.empresa = empresa

    def tipo(self):
        return "Camion"

    def velocidad_min(self):
        return 10

    def velocidad_max(self):
        return 90

    def info_especifica(self):
        print("Empresa:", self.empresa)
        print("Capacidad:", self.capacidad_ton)


class TucTuc(Vehiculo):
    def __init__(self, placa, propietario, color):
        super().__init__(placa, propietario)
        self.color = color

    def tipo(self):
        return "TucTuc"

    def velocidad_min(self):
        return 5

    def velocidad_max(self):
        return 50

    def info_especifica(self):
        print("Color:", self.color)


class Trailer(Vehiculo):
    def __init__(self, placa, propietario, empresa):
        super().__init__(placa, propietario)
        self.empresa = empresa

    def tipo(self):
        return "Trailer"

    def velocidad_min(self):
        return 20

    def velocidad_max(self):
        return 100

    def info_especifica(self):
        print("Empresa:", self.empresa)


# ==============================
# FACTORY METHOD
# ==============================
class CreadorVehiculo(ABC):

    @abstractmethod
    def crear_vehiculo(self, placa, propietario, **kwargs):
        pass

    def registrar(self, placa, propietario, **kwargs):
        return self.crear_vehiculo(placa, propietario, **kwargs)


class CreadorAutomovil(CreadorVehiculo):
    def crear_vehiculo(self, placa, propietario, **kwargs):
        return Automovil(placa, propietario,
                         kwargs.get("modelo"),
                         kwargs.get("color"))


class CreadorMoto(CreadorVehiculo):
    def crear_vehiculo(self, placa, propietario, **kwargs):
        return Moto(placa, propietario,
                    kwargs.get("cilindrada"),
                    kwargs.get("tipo_moto"))


class CreadorCamion(CreadorVehiculo):
    def crear_vehiculo(self, placa, propietario, **kwargs):
        return Camion(placa, propietario,
                      kwargs.get("capacidad_ton"),
                      kwargs.get("empresa"))


class CreadorTucTuc(CreadorVehiculo):
    def crear_vehiculo(self, placa, propietario, **kwargs):
        return TucTuc(placa, propietario,
                      kwargs.get("color"))


class CreadorTrailer(CreadorVehiculo):
    def crear_vehiculo(self, placa, propietario, **kwargs):
        return Trailer(placa, propietario,
                       kwargs.get("empresa"))


# ==============================
# SISTEMA
# ==============================
class SistemaRastreo:

    def __init__(self):
        self.flota = {}

    def obtener_fabrica(self, tipo):
        tipo = tipo.lower()

        if tipo in ["automovil", "auto", "carro"]:
            return CreadorAutomovil()
        elif tipo == "moto":
            return CreadorMoto()
        elif tipo == "camion":
            return CreadorCamion()
        elif tipo in ["tuctuc", "tuc"]:
            return CreadorTucTuc()
        elif tipo == "trailer":
            return CreadorTrailer()
        else:
            return None

    def agregar_vehiculo(self, tipo, placa, propietario, **kwargs):
        fabrica = self.obtener_fabrica(tipo)

        if not fabrica:
            print("Tipo no valido")
            return None

        vehiculo = fabrica.registrar(placa, propietario, **kwargs)
        self.flota[vehiculo.placa] = vehiculo
        return vehiculo

    def listar(self):
        for v in self.flota.values():
            print(v.placa, "-", v.tipo(), "-", v.propietario)

    def simular(self):
        print("\nSimulando movimiento...\n")
        for v in self.flota.values():
            v.simular_movimiento()


# ==============================
# REGISTRO POR CONSOLA
# ==============================
def registrar_por_consola(sistema):
    tipo = input("Tipo (automovil, moto, camion, tuctuc, trailer): ")
    placa = input("Placa: ")
    propietario = input("Propietario: ")

    if tipo in ["automovil", "auto", "carro"]:
        modelo = input("Modelo: ")
        color = input("Color: ")
        sistema.agregar_vehiculo(tipo, placa, propietario,
                                 modelo=modelo, color=color)

    elif tipo == "moto":
        cilindrada = int(input("Cilindrada: "))
        tipo_moto = input("Tipo: ")
        sistema.agregar_vehiculo(tipo, placa, propietario,
                                 cilindrada=cilindrada, tipo_moto=tipo_moto)

    elif tipo == "camion":
        capacidad = float(input("Capacidad: "))
        empresa = input("Empresa: ")
        sistema.agregar_vehiculo(tipo, placa, propietario,
                                 capacidad_ton=capacidad, empresa=empresa)

    elif tipo in ["tuctuc", "tuc"]:
        color = input("Color: ")
        sistema.agregar_vehiculo(tipo, placa, propietario,
                                 color=color)

    elif tipo == "trailer":
        empresa = input("Empresa: ")
        sistema.agregar_vehiculo(tipo, placa, propietario,
                                 empresa=empresa)

    else:
        print("Tipo no valido")


# ==============================
# MAIN
# ==============================
def main():
    sistema = SistemaRastreo()

    while True:
        print("\n1. Registrar")
        print("2. Listar")
        print("3. Simular")
        print("4. Salir")

        op = input("Opcion: ")

        if op == "1":
            registrar_por_consola(sistema)
        elif op == "2":
            sistema.listar()
        elif op == "3":
            sistema.simular()
        elif op == "4":
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()