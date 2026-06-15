# ============================================================
# Programa 2: Programación Orientada a Objetos (POO)
# Archivo: mascota.py
# Autor: Leython Josue Hidalgo Valdez
# ============================================================
# En este archivo se define la CLASE Mascota, evidenciando el uso de:
#   - Clase
#   - Atributos
#   - Métodos
#   - Abstracción (se modela una mascota del mundo real)
# ============================================================


class Mascota:
    """
    Clase que representa una mascota.
    Abstracción de una mascota real con sus datos básicos
    y sus comportamientos (mostrar información y hacer sonido).
    """

    def __init__(self, nombre, especie, edad):
        """
        Método constructor.
        Inicializa los atributos de cada objeto Mascota.

        Atributos:
            nombre (str): nombre de la mascota.
            especie (str): especie de la mascota.
            edad (int): edad de la mascota en años.
        """
        self.nombre = nombre      # Atributo: nombre
        self.especie = especie    # Atributo: especie
        self.edad = edad          # Atributo: edad

    def mostrar_informacion(self):
        """
        Método que muestra de forma organizada la información
        del objeto (la mascota).
        """
        print("=" * 40)
        print("   INFORMACIÓN DE LA MASCOTA")
        print("=" * 40)
        print(f"  Nombre  : {self.nombre}")
        print(f"  Especie : {self.especie}")
        print(f"  Edad    : {self.edad} año(s)")
        print("=" * 40)

    def hacer_sonido(self):
        """
        Método que muestra el sonido que hace la mascota
        según su especie. Si la especie no está registrada,
        muestra un sonido genérico.
        """
        # Diccionario con los sonidos según la especie (en minúsculas)
        sonidos = {
            "perro": "Guau guau!",
            "gato": "Miau miau!",
            "pajaro": "Pío pío!",
            "pájaro": "Pío pío!",
            "vaca": "Muuu!",
            "pez": "Blub blub..."
        }

        # Se busca el sonido; si no existe, se usa uno genérico
        sonido = sonidos.get(self.especie.lower(), "Hace un sonido...")
        print(f"  {self.nombre} dice: {sonido}")
