"""
Por otro lado, la entidad **Usuario** se registra con su nombre y mantiene un saldo monetario en su cuenta. 
El usuario puede realizar dos acciones operativas: agregar más saldo a su cuenta y rentar un scooter específico."
"""

from scooter import Scooter

class Usuario:
    # Constructor 
    def __init__(self, nombre: str = "Sin definir", saldo: float = 0.0):
        # Atributos
        self.__nombre = nombre
        self.__saldo = saldo

    # getters
    def getNombre(self) -> str:
        return self.__nombre

    def getSaldo(self) -> float:
        return self.__saldo

    # setters
    def setNombre(self, nombre: str):
        self.__nombre = nombre

    def setSaldo(self, saldo: float):
        self.__saldo = saldo

    # métodos de la clase "Usuario"
    def agregarSaldo(self, cantidad: float):
        #parámetro de saldo a agregar (cantidad) en float (decimales).
        self.__saldo += cantidad
        print("Saldo agregado correctamente.")

    def rentarScooter(self, scooter: Scooter):
        # Validación de si esta disponible.
        if scooter.getDisponible():
            scooter.desbloquear()
            print(self.__nombre, "ha rentado el scooter", scooter.getIdentificador())
        else:
            print("El scooter no está disponible.")