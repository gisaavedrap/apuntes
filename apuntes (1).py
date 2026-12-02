# Sistema de Gestión de Playlist Musical
# Requiere Python 3.10 o superior por el uso de match-case.

playlist = []


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Mostrar canciones")
    print("2. Actualizar populares")
    print("3. Eliminar canción")
    print("4. Buscar canción")
    print("5. Agregar canción")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción: "))
        return opcion
    except:
        print("Error: debe ingresar un número entero.")
        return 0


def validar_nombre(nombre):
    return nombre.strip() != "" and len(nombre.strip()) >= 2


def validar_minutos(minutos):
    return minutos >= 2


def validar_descargas(descargas):
    return descargas > 0


def buscar_cancion(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i
    return -1


# Programa principal
while True:
    mostrar_menu()
    opcion = leer_opcion()

    match opcion:

        case 1:
            # Mostrar canciones
            for cancion in playlist:
                if cancion["descargas"] > 500:
                    cancion["popular"] = True
                else:
                    cancion["popular"] = False

            if len(playlist) == 0:
                print("La playlist está vacía.")
            else:
                print("\n=== LISTA DE CANCIONES ===")
                for cancion in playlist:
                    print("Nombre:", cancion["nombre"])
                    print("Duración (min):", cancion["minutos"])
                    print("Descargas:", cancion["descargas"])

                    if cancion["popular"]:
                        print("Estado: POPULAR")
                    else:
                        print("Estado: ESTÁNDAR")

                    print("--------------------------------------------")

        case 2:
            # Actualizar populares
            for cancion in playlist:
                if cancion["descargas"] > 500:
                    cancion["popular"] = True
                else:
                    cancion["popular"] = False

            print("Canciones populares actualizadas.")

        case 3:
            # Eliminar canción
            nombre = input("Ingrese el nombre de la canción que desea eliminar: ")
            posicion = buscar_cancion(playlist, nombre)

            if posicion != -1:
                playlist.pop(posicion)
                print("Canción eliminada correctamente.")
            else:
                print(f"La canción '{nombre}' no se encuentra en la playlist.")

        case 4:
            # Buscar canción
            nombre = input("Ingrese el nombre de la canción que desea buscar: ")
            posicion = buscar_cancion(playlist, nombre)

            if posicion != -1:
                cancion = playlist[posicion]
                print("Canción encontrada:")
                print("Posición:", posicion + 1)
                print("Nombre:", cancion["nombre"])
                print("Duración (min):", cancion["minutos"])
                print("Descargas:", cancion["descargas"])

                if cancion["popular"]:
                    print("Estado: POPULAR")
                else:
                    print("Estado: ESTÁNDAR")
            else:
                print(f"La canción '{nombre}' no se encuentra en la playlist.")

        case 5:
            # Agregar canción
            nombre = input("Ingrese el nombre de la canción: ")

            if not validar_nombre(nombre):
                print("Error: el nombre no puede estar vacío y debe tener al menos 2 caracteres.")
            else:
                try:
                    minutos = int(input("Ingrese la duración en minutos: "))

                    if not validar_minutos(minutos):
                        print("Error: la duración debe ser mayor o igual a 2.")
                    else:
                        try:
                            descargas = int(input("Ingrese la cantidad de descargas: "))

                            if not validar_descargas(descargas):
                                print("Error: las descargas deben ser mayores que 0.")
                            else:
                                cancion = {
                                    "nombre": nombre.strip(),
                                    "minutos": minutos,
                                    "descargas": descargas,
                                    "popular": False
                                }

                                playlist.append(cancion)
                                print("Canción agregada correctamente.")

                        except:
                            print("Error: las descargas deben ser un número entero.")

                except:
                    print("Error: la duración debe ser un número entero.")

        case 6:
            print("Gracias por usar el gestor de playlist. ¡Hasta luego!")
            break

        case _:
            print("Opción no válida. Intente nuevamente.")
