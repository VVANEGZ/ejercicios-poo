from carro import Carro
from scooter import Scooter
from usuario import Usuario

# EJEMPLOS DE CARRO:
# Carro 1: Usamos el "constructor vacío" (tomará los valores por defecto)
carro_1 = Carro()

# Carro 2: Usamos el constructor con parámetros
carro_2 = Carro("Negro", 2026, "XV-777")

# Imprimimos para comprobar que los getters funcionan
print("CARRO 1 (Constructor vacío):")
print(f"Color: {carro_1.get_color()} | Año: {carro_1.get_año()} | Serie: {carro_1.get_serie()}\n")

print("CARRO 2 (Constructor con parámetros):")
print(f"Color: {carro_2.get_color()} | Año: {carro_2.get_año()} | Serie: {carro_2.get_serie()}")


# DEFINICIÓN DE USUARIOS
usuario_0 = Usuario()

#EJEMPLO DE USUARIO indefinido

# -------------------------

# EJEMPLO DE USUARIO definido
usuario_1 = Usuario("Hernán", 500.75)

print("\nUSUARIO:")
print(f"Nombre: {usuario_1.getNombre()}")
print(f"Saldo: ${usuario_1.getSaldo()}")

usuario_1.agregarSaldo(100)

print(f"Saldo después de agregar $100: ${usuario_1.getSaldo()}")


# EJEMPLO DE SCOOTER
scooter_1 = Scooter("S-001", 75, True)

print("\nSCOOTER:")
print(f"Identificador: {scooter_1.getIdentificador()}")
print(f"Batería: {scooter_1.getBateria()}%")
print(f"Disponible: {scooter_1.getDisponible()}")

# El usuario renta el scooter
usuario_1.rentarScooter(scooter_1)

print(f"Disponible después de rentarlo: {scooter_1.getDisponible()}")

# Termina el viaje
scooter_1.terminarViaje()

print(f"Disponible después de terminar el viaje: {scooter_1.getDisponible()}")

# Recargar scooter
scooter_1.recargar()

print(f"Batería después de recargar: {scooter_1.getBateria()}%")