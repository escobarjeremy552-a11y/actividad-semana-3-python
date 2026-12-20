# SISTEMA DE GESTION DE MASCOTAS
# PROGRAMACION TRADICIONAL

mascotas = []


def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    mascotas.append(mascota)

    print("\nMascota registrada correctamente.")


def mostrar_mascotas():
    print("\n--- LISTA DE MASCOTAS ---")

    if len(mascotas) == 0:
        print("No hay mascotas registradas.")
    else:
        for i, mascota in enumerate(mascotas, start=1):
            print("\nMascota N°", i)
            print("Nombre:", mascota["nombre"])
            print("Especie:", mascota["especie"])
            print("Edad:", mascota["edad"], "años")


def menu():
    while True:
        print("\n===== SISTEMA DE GESTION DE MASCOTAS =====")
        print("1. Registrar mascota")
        print("2. Mostrar mascotas")
        print("3. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_mascota()
        elif opcion == "2":
            mostrar_mascotas()
        elif opcion == "3":
            print("Gracias por utilizar el sistema.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")


menu()
