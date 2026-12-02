peliculas = []


def mostrar_menu():
    print("\n--- GESTOR DE PELÍCULAS ---")
    print("1. Mostrar películas")
    print("2. Actualizar recomendadas")
    print("3. Eliminar película")
    print("4. Buscar película")
    print("5. Agregar película")
    print("6. Salir")


def leer_opcion():
    try:
        opcion = int(input("Elige una opción: "))
        return opcion
    except:
        return 0


def validar_nombre(nombre):
    if nombre.strip() != "" and len(nombre.strip()) >= 2:
        return True
    return False


def validar_duracion(duracion):
    if duracion >= 2:
        return True
    return False


def validar_votos(votos):
    if votos > 0:
        return True
    return False


def actualizar_recomendadas(lista):
    for pelicula in lista:
        if pelicula["votos"] > 500:
            pelicula["recomendada"] = True
        else:
            pelicula["recomendada"] = False


def buscar_pelicula(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i
    return -1


def agregar_pelicula(lista):
    nombre = input("Ingresa el nombre de la película: ")

    if validar_nombre(nombre):
        try:
            duracion = int(input("Ingresa la duración en minutos: "))
            if validar_duracion(duracion):
                try:
                    votos = int(input("Ingresa la cantidad de votos: "))
                    if validar_votos(votos):
                        pelicula = {
                            "nombre": nombre,
                            "duracion": duracion,
                            "votos": votos,
                            "recomendada": False
                        }
                        lista.append(pelicula)
                        print("Película agregada correctamente.")
                    else:
                        print("Los votos deben ser mayores que 0.")
                except:
                    print("Debes ingresar un número entero para los votos.")
            else:
                print("La duración debe ser de al menos 2 minutos.")
        except:
            print("Debes ingresar un número entero para la duración.")
    else:
        print("El nombre no puede estar vacío y debe tener al menos 2 caracteres.")


while True:
    mostrar_menu()
    opcion = leer_opcion()

    match opcion:
        case 1:
            actualizar_recomendadas(peliculas)

            if len(peliculas) == 0:
                print("No hay películas registradas.")
            else:
                for pelicula in peliculas:
                    print("\nNombre:", pelicula["nombre"])
                    print("Duración:", pelicula["duracion"], "minutos")
                    print("Votos:", pelicula["votos"])
                    print("Recomendada:", pelicula["recomendada"])

        case 2:
            actualizar_recomendadas(peliculas)
            print("Películas recomendadas actualizadas.")

        case 3:
            nombre = input("Ingresa el nombre de la película que deseas eliminar: ")
            posicion = buscar_pelicula(peliculas, nombre)

            if posicion != -1:
                peliculas.pop(posicion)
                print("Película eliminada correctamente.")
            else:
                print("La película '" + nombre + "' no se encuentra en la lista.")

        case 4:
            nombre = input("Ingresa el nombre de la película que deseas buscar: ")
            posicion = buscar_pelicula(peliculas, nombre)

            if posicion != -1:
                pelicula = peliculas[posicion]
                print("Película encontrada en la posición", posicion + 1)
                print("Nombre:", pelicula["nombre"])
                print("Duración:", pelicula["duracion"], "minutos")
                print("Votos:", pelicula["votos"])
                print("Recomendada:", pelicula["recomendada"])
            else:
                print("La película '" + nombre + "' no se encuentra en la lista.")

        case 5:
            agregar_pelicula(peliculas)

        case 6:
            print("Gracias por usar el gestor de películas. ¡Hasta luego!")
            break

        case _:
            print("Opción inválida. Intenta nuevamente.")
