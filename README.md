# Sistema de Gestión de Mascotas

## Datos del estudiante

**Nombre completo:** Leython Josue Hidalgo Valdez

---

## Descripción del proyecto

Este proyecto consiste en un pequeño **sistema de gestión de mascotas** desarrollado en **Python**,
resolviendo el mismo problema (registrar y mostrar la información básica de una mascota) mediante
**dos enfoques de programación diferentes**:

1. **Programación Tradicional** (estructurada, con funciones).
2. **Programación Orientada a Objetos (POO)** (con clases y objetos).

Los datos mínimos que maneja cada mascota son: **nombre**, **especie** y **edad**.

---

## Estructura del repositorio

```
Repositorio GitHub
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

---

## Programa 1: Programación Tradicional

Ubicado en la carpeta `programacion_tradicional/tradicional.py`.

Esta solución utiliza únicamente **variables y funciones**; **no** se emplean clases ni objetos.

- Solicita los datos de la mascota **por teclado** (nombre, especie y edad).
- Valida que la edad sea un número entero positivo.
- Muestra la información registrada de forma **organizada**.

### Cómo ejecutarlo

```bash
cd programacion_tradicional
python tradicional.py
```

---

## Programa 2: Programación Orientada a Objetos (POO)

Ubicado en la carpeta `programacion_poo/`, separado en dos archivos:

- **`mascota.py`**: define la clase **`Mascota`** con:
  - **Atributos:** `nombre`, `especie` y `edad`.
  - **Métodos:** `mostrar_informacion()` y `hacer_sonido()`.
- **`main.py`**: crea **al menos dos objetos** de la clase `Mascota` y ejecuta sus métodos
  para mostrar la información de cada uno.

Este programa evidencia los conceptos de **clase, objeto, atributos, métodos y abstracción**.

### Cómo ejecutarlo

```bash
cd programacion_poo
python main.py
```

---

## Reflexión: diferencias entre Programación Tradicional y POO

Al desarrollar el mismo problema con ambos enfoques pude notar varias diferencias importantes:

- **Organización del código:** En la programación tradicional el programa se organiza en
  **funciones** que reciben y devuelven datos sueltos (variables). En la POO, los datos y los
  comportamientos se agrupan dentro de una **clase**, lo que mantiene todo más ordenado y unido.

- **Manejo de los datos:** En el enfoque tradicional el nombre, la especie y la edad viajan como
  variables independientes entre las funciones. En POO, esos mismos datos son **atributos** que
  pertenecen a cada objeto, por lo que cada mascota "lleva consigo" su propia información.

- **Reutilización:** Con la POO es muy sencillo crear **muchas mascotas** (objetos) a partir de una
  sola clase, sin repetir código. En el enfoque tradicional habría que repetir o adaptar las
  funciones para manejar varios registros.

- **Escalabilidad y mantenimiento:** La programación tradicional es más directa y fácil para
  programas pequeños. Sin embargo, cuando un proyecto crece, la POO resulta más **escalable y fácil
  de mantener**, porque cada objeto encapsula sus propios datos y comportamientos (abstracción).

**Conclusión:** ambos paradigmas resuelven el problema correctamente. El enfoque tradicional es
ideal para tareas simples y rápidas, mientras que la POO ofrece mayor orden, reutilización y
escalabilidad cuando los programas se vuelven más grandes y complejos.
