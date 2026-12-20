
# SISTEMA DE GESTION DE MASCOTAS
# PROGRAMACION TRADICIONAL
# Este programa permite registrar y mostrar mascotas
# utilizando variables, listas, diccionarios y funciones.

# Lista donde se almacenaran todas las mascotas registradas
mascotas = []


# Funcion para registrar una nueva mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    # Solicitar los datos de la mascota al usuario
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    # Crear un diccionario con la informacion ingresada
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    # Agregar el diccionario a la lista de mascotas
    mascotas.append(mascota)

    print("\nMascota registrada correctamente.")


# Funcion para mostrar todas las mascotas registradas
def mostrar_mascotas():
    print("\n--- LISTA DE MASCOTAS ---")

    # Comprobar si la lista esta vacia
    if len(mascotas) == 0:
        print("No hay mascotas registradas.")
    else:
        # Recorrer la lista y mostrar los datos de cada mascota
        for i, mascota in enumerate(mascotas, start=1):
            print("\nMascota N°", i)
            print("Nombre:", mascota["nombre"])
            print("Especie:", mascota["especie"])
            print("Edad:", mascota["edad"], "años")


# Funcion principal que controla el menu del programa
def menu():
    # Mantener el menu activo hasta que el usuario decida salir
    while True:
        print("\n===== SISTEMA DE GESTION DE MASCOTAS =====")
        print("1. Registrar mascota")
        print("2. Mostrar mascotas")
        print("3. Salir")

        # Leer la opcion seleccionada por el usuario
        opcion = input("Seleccione una opcion: ")

        # Ejecutar la funcion correspondiente a cada opcion
        if opcion == "1":
            registrar_mascota()
        elif opcion == "2":
            mostrar_mascotas()
        elif opcion == "3":
            print("Gracias por utilizar el sistema.")
            break
        else:
            # Mostrar un mensaje si la opcion no es valida
            print("Opcion no valida. Intente nuevamente.")


# Iniciar la ejecucion del programa
menu()
