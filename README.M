# Sistema de Gestión de Restaurante – Sabores del Ecuador

## 1. Datos del estudiante

- **Nombre completo:** TAYRON JAVIER PARRAGA ZAMBRANO
- **Universidad:** UNIVERSIDAD ESTATAL DE LA AMAZONIA
- **Carrera:** TECNOLOGIA DE LA INFORMACIÓN
- **Paralelo:** D
- **Asignatura:** Programación Orientada a Objetos
- **Actividad:** Semana 4

## 2. Descripción del sistema

El presente proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python, aplicando los fundamentos de la Programación Orientada a Objetos (POO).

El sistema permite registrar productos y clientes, controlar la disponibilidad de los productos, gestionar los pedidos, calcular el total a pagar y presentar la información de manera organizada en consola.

## 3. Estructura del proyecto

```text
Sistema-Restaurante-Modular-POO/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidades de los archivos

- **producto.py:** Contiene la clase Producto, encargada de representar los platos, bebidas y postres del restaurante.
- **cliente.py:** Contiene la clase Cliente, que almacena los datos personales de ejemplo, número de mesa y productos solicitados.
- **restaurante.py:** Contiene la clase Restaurante, responsable de administrar los productos, clientes y consumos registrados.
- **main.py:** Es el archivo principal del programa, donde se crean los objetos y se ejecutan los métodos que demuestran el funcionamiento del sistema.
- **__init__.py:** Permite identificar las carpetas como paquetes de Python.
- **README.md:** Contiene la documentación general del proyecto.

## 4. Características de POO aplicadas

- Clases y objetos.
- Constructores __init__().
- Atributos y métodos.
- Método especial __str__().
- Importaciones entre módulos.
- Separación de responsabilidades.
- Organización modular del software.

## 5. Ejecución del programa

Desde la terminal de Visual Studio Code, ejecutar:

```bash
python restaurante_app/main.py
```

## 6. Reflexión sobre la modularización

La modularización del software permite organizar el código en archivos independientes, facilitando su comprensión, mantenimiento y reutilización. Al separar las responsabilidades entre los modelos, los servicios y el archivo principal, cada componente cumple una función específica dentro del sistema.

Esta práctica me permitió comprender la importancia de desarrollar programas ordenados y estructurados mediante la Programación Orientada a Objetos.
La modularización del software es importante porque permite organizar el código en archivos independientes, asignando responsabilidades específicas a cada clase. En el sistema desarrollado, los modelos representan la información de los productos y clientes, mientras que el servicio administra los registros y el archivo principal ejecuta las operaciones. Esta organización facilita la comprensión, el mantenimiento, la reutilización del código y la incorporación de nuevas funcionalidades en el futuro.
