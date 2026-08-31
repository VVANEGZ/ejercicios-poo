"""
"Se requiere diseñar la lógica para una aplicación de renta de scooters. 
En el sistema, cada **Scooter** cuenta con un número de identificación (ej. 'S-001'), 
un nivel de batería (del 0 al 100) y 
un estado lógico que indica si está disponible para usarse o no. 
Los scooters pueden ejecutar tres acciones: desbloquearse para iniciar un viaje, terminar su viaje, y recargar su batería al 100%.

Por otro lado, la entidad **Usuario** se registra con su nombre y mantiene un saldo monetario en su cuenta. 
El usuario puede realizar dos acciones operativas: agregar más saldo a su cuenta y rentar un scooter específico."
"""

class Scooter:
    # Constructor con valores por defecto
    def __init__(self, identificador: str = "S-000", bateria: int = 100, disponible: bool = True):
        # Atributos privados
        self.__identificador = identificador
        self.__bateria = bateria
        self.__disponible = disponible

    # GETTERS
    def getIdentificador(self) -> str:
        return self.__identificador

    def getBateria(self) -> int:
        return self.__bateria

    def getDisponible(self) -> bool:
        return self.__disponible

    # SETTERS
    def setIdentificador(self, identificador: str):
        self.__identificador = identificador

    def setBateria(self, bateria: int):
        self.__bateria = bateria

    def setDisponible(self, disponible: bool):
        self.__disponible = disponible

    # MÉTODOS
    def desbloquear(self):
        if self.__disponible:
            self.__disponible = False
            print("Scooter desbloqueado. Viaje iniciado.")
        else:
            print("El scooter no está disponible.")

    def terminarViaje(self):
        self.__disponible = True
        print("Viaje terminado. Scooter disponible nuevamente.")

    def recargar(self):
        self.__bateria = 100
        print("Scooter recargado al 100%.")