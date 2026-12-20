
# SISTEMA DE GESTION DE MASCOTAS
# PROGRAMACION ORIENTADA A OBJETOS

from mascota import Mascota

# Crear una lista para almacenar las mascotas
mascotas = []

print("====================================")
print(" SISTEMA DE GESTION DE MASCOTAS POO")
print("====================================")

# Registrar dos mascotas
for i in range(2):

    print("\nRegistro de mascota numero", i + 1)

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    mascota = Mascota(nombre, especie, edad)

    mascotas.append(mascota)

# Mostrar informacion de las mascotas
print("\n========== MASCOTAS REGISTRADAS ==========")

for mascota in mascotas:
    mascota.mostrar_informacion()
    mascota.hacer_sonido()

print("\nPrograma finalizado correctamente.")

