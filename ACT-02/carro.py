class Carro:
    # 1. Nuestro único constructor (__init__)
    # Le ponemos valores por defecto para que funcione como constructor vacío Y con parámetros
    
    def __init__(self, color: str = "Sin definir", año: int = 0, serie: str = "0000-0000"):
        # 2. Atributos privados (usando los dobles guiones bajos __ )
        self.__color = color
        self.__año = año
        self.__serie = serie

    # 3. GETTERS
    def get_color(self) -> str:
        return self.__color
        
    def get_año(self) -> int:
        return self.__año
        
    def get_serie(self) -> str:
        return self.__serie

    # 4. SETTERS
    def set_color(self, color: str):
        self.__color = color
        
    def set_año(self, año: int):
        self.__año = año
        
    def set_serie(self, serie: str):
        self.__serie = serie

