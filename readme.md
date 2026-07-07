# Sistema de Gestión de Restaurante

## Estudiante
**Nombre:** Jhair Matias Riofrio Rios

## Descripción del sistema

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar productos y clientes, almacenarlos en listas y administrar la información mediante una clase de servicio.

El objetivo principal es aplicar correctamente identificadores descriptivos, tipos de datos básicos, listas, clases, objetos, constructores, importaciones y el método especial `__str__()` dentro de un proyecto organizado de forma modular.

---

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

### Descripción de cada archivo

- **modelos/producto.py:** Contiene la clase `Producto`, que representa los productos disponibles en el restaurante.
- **modelos/cliente.py:** Contiene la clase `Cliente`, que representa la información de los clientes.
- **servicios/restaurante.py:** Contiene la clase `Restaurante`, encargada de administrar las listas de productos y clientes.
- **main.py:** Punto de inicio del programa donde se crean los objetos, se agregan al sistema y se muestra la información registrada.

---

## Tipos de datos utilizados

En el proyecto se emplean los siguientes tipos de datos:

- **str:** Para nombres, descripciones y otra información textual.
- **int:** Para cantidades o identificadores numéricos.
- **float:** Para representar precios de los productos.
- **bool:** Para indicar estados como disponibilidad o cliente activo.
- **list:** Para almacenar colecciones de objetos, como productos y clientes registrados.

---

## Características del proyecto

- Programación Orientada a Objetos.
- Uso de clases y objetos.
- Constructores mediante `__init__()`.
- Método especial `__str__()`.
- Organización modular del código.
- Importaciones entre módulos.
- Uso de listas para almacenar objetos.
- Identificadores descriptivos siguiendo las convenciones de Python.

---

## Reflexión

El uso de identificadores descriptivos facilita la comprensión y el mantenimiento del código. Asimismo, seleccionar correctamente los tipos de datos permite representar la información de manera adecuada y evitar errores durante la ejecución del programa. La organización modular mejora la estructura del proyecto, favorece la reutilización del código y hace que el desarrollo sea más ordenado. Finalmente, el uso de listas permite administrar múltiples objetos de forma sencilla y eficiente, aplicando buenas prácticas de Programación Orientada a Objetos.

---

## Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
