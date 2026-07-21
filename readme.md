# Sistema Centralizado de Registro de Visitantes 🏛️

![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)
![Entorno](https://img.shields.io/badge/IDE-Visual_Studio_Code-007ACC.svg)
![Estado](https://img.shields.io/badge/Estado-Completado-success.svg)

## 📌 Descripción del Proyecto

Este proyecto implementa una solución algorítmica en Python para gestionar el registro de visitantes en un museo compuesto por múltiples salas. El objetivo principal de la aplicación es procesar los ingresos por cada sala de forma independiente y consolidar una **lista única de visitantes**, garantizando la eliminación automática de registros duplicados en caso de que una persona recorra más de una instalación.

## 🚀 Arquitectura y Estructuras de Datos

La solución está diseñada priorizando la eficiencia computacional y las buenas prácticas de la programación avanzada:

* **Estructura Principal (`set`):** Se descartó el uso de listas (`list`) o tuplas (`tuple`) debido a que permiten elementos duplicados, lo que exigiría validaciones iterativas con una complejidad de tiempo lineal de $\mathcal{O}(n)$. En su lugar, se implementó la estructura de datos de conjuntos (`set`), basada en tablas hash, logrando una complejidad de $\mathcal{O}(1)$ para validación e inserción.
* **Operaciones de Conjuntos:** La consolidación de la lista maestra utiliza operadores de unión mutables (`|=`), delegando el filtrado de duplicidad directamente al motor interno de Python para un rendimiento óptimo.

## 🛠️ Tecnologías y Entorno

* **Lenguaje:** Python 3.x
* **Entorno de Desarrollo Requerido / Sugerido:** Visual Studio Code (VSC)
* **Paradigmas:** Programación estructurada y manipulación de estructuras de datos avanzadas.

## ⚙️ Instalación y Ejecución

1. Clonar este repositorio en tu máquina local:
   ```bash
   git clone [https://github.com/Sergio25-prog/avan_s4.git](https://github.com/Sergio25-prog/avan_s4.git)

2. Abrir el proyecto en Visual Studio Code.

3. Ejecutar el script principal desde la terminal integrada:

Bash
python dictionary.py
📊 Salida Esperada
Al ejecutar el programa con el set de datos de prueba, el sistema generará una salida por consola consolidando a todos los visitantes únicos, independientemente de la cantidad de salas que hayan visitado:


Salida:
Lista Única de Visitantes:
Pedro
Carlos
Manuel
Laura
Juan
Elena
Luis
(Nota: El orden de impresión puede variar debido a la naturaleza algorítmica desordenada de la estructura set, pero la unicidad de los datos está 100% garantizada).

🎓 Contexto Académico
Este proyecto fue desarrollado como parte de las evaluaciones del ciclo final de la carrera de Ingeniería.

Institución: Instituto Profesional IACC

Asignatura: Programación Avanzada

Módulo: Semana 4 - Colecciones de datos típicas de Python

Autor: [Sergio Delgado]

Desarrollado con un enfoque de consultoría técnica y altos estándares de calidad de software.