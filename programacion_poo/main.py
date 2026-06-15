# ============================================================
# Programa 2: Programación Orientada a Objetos (POO)
# Archivo: main.py
# Autor: Leython Josue Hidalgo Valdez
# ============================================================
# Este archivo es el programa principal.
# Aquí se importa la clase Mascota desde el archivo mascota.py,
# se crean al menos DOS objetos de la clase y se ejecutan
# sus métodos para mostrar la información de cada uno.
# ============================================================

# Se importa la clase Mascota desde el módulo mascota.py
from mascota import Mascota


def main():
    """
    Función principal del programa POO.
    Crea varios objetos de la clase Mascota y ejecuta sus métodos.
    """
    print("\n*** SISTEMA DE GESTIÓN DE MASCOTAS (POO) ***\n")

    # Creación del primer objeto de la clase Mascota
    mascota1 = Mascota("Firulais", "Perro", 4)

    # Creación del segundo objeto de la clase Mascota
    mascota2 = Mascota("Michi", "Gato", 2)

    # (Opcional) tercer objeto para demostrar reutilización de la clase
    mascota3 = Mascota("Piolín", "Pájaro", 1)

    # Se guardan los objetos en una lista para recorrerlos fácilmente
    lista_mascotas = [mascota1, mascota2, mascota3]

    # Se recorre la lista y se ejecutan los métodos de cada objeto
    for mascota in lista_mascotas:
        mascota.mostrar_informacion()   # Muestra los datos del objeto
        mascota.hacer_sonido()          # Ejecuta el método de sonido
        print()                         # Línea en blanco para separar


# Punto de entrada del programa
if __name__ == "__main__":
    main()
