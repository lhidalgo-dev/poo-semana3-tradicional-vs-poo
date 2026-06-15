# ============================================================
# Programa 1: Programación Tradicional
# Sistema de gestión de mascotas (sin clases ni objetos)
# Autor: Leython Josue Hidalgo Valdez
# ============================================================
# En este programa se utiliza únicamente el paradigma tradicional:
# variables, funciones y entrada de datos por teclado.
# NO se utilizan clases ni objetos.
# ============================================================


def registrar_mascota():
    """
    Solicita al usuario los datos de la mascota mediante el teclado
    y los devuelve almacenados en variables.
    Datos solicitados: nombre, especie y edad.
    """
    print("=" * 40)
    print("   REGISTRO DE MASCOTA (Tradicional)")
    print("=" * 40)

    # Solicitar los datos por teclado
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Validar que la edad sea un número entero válido
    edad = validar_edad()

    # Se devuelven los tres datos para usarlos en otra función
    return nombre, especie, edad


def validar_edad():
    """
    Solicita la edad y valida que sea un número entero positivo.
    Repite la solicitud hasta que el dato ingresado sea correcto.
    """
    while True:
        entrada = input("Ingrese la edad de la mascota (años): ")
        # Verifica que la entrada sea un número
        if entrada.isdigit():
            return int(entrada)
        else:
            print("  -> Error: ingrese solo números enteros positivos.")


def mostrar_informacion(nombre, especie, edad):
    """
    Muestra de forma organizada la información de la mascota
    que se registró previamente.
    """
    print()
    print("=" * 40)
    print("   INFORMACIÓN DE LA MASCOTA REGISTRADA")
    print("=" * 40)
    print(f"  Nombre  : {nombre}")
    print(f"  Especie : {especie}")
    print(f"  Edad    : {edad} año(s)")
    print("=" * 40)


def main():
    """
    Función principal que controla el flujo del programa:
    1. Registra la mascota.
    2. Muestra la información registrada.
    """
    # Registrar los datos de la mascota
    nombre, especie, edad = registrar_mascota()

    # Mostrar la información de forma organizada
    mostrar_informacion(nombre, especie, edad)

    print("\n¡Mascota registrada correctamente!")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
