"""
Sistema de Registro de Visitantes del Museo
Autor: [Sergio Delgado]
Propósito: Consolidar registros de visitantes de múltiples salas en una lista única.
Estructuras utilizadas: Diccionarios (para agrupar salas) y Sets (para unicidad).
"""

def procesar_visitantes():
    # 1. Se define un diccionario que contiene un conjunto (set) por cada sala.
    # Los sets ignorarán automáticamente cualquier elemento duplicado que se intente ingresar.
    registro_salas = {
        "sala_1": {"Pedro", "Laura", "Luis"},
        "sala_2": {"Carlos", "Laura", "Elena"}, # Laura está duplicada entre salas
        "sala_3": {"Manuel", "Juan", "Pedro"}   # Pedro está duplicado entre salas
    }

    # 2. Se inicializa un conjunto vacío para almacenar la totalidad de visitantes únicos
    visitantes_unicos = set()

    # 3. Operación Avanzada: Se itera sobre los valores del diccionario (los sets de cada sala)
    # y se actualiza el conjunto principal usando la operación de unión por asignación (|=)
    for visitantes_sala in registro_salas.values():
        visitantes_unicos |= visitantes_sala

    # 4. Formateo de Salida: Aunque los sets son desordenados, se puede convertir a lista
    # para manipulación final.
    lista_final = list(visitantes_unicos)

    # 5. Despliegue de resultados
    print("Salida:")
    print("Lista Única de Visitantes:")
    for visitante in lista_final:
        print(visitante)

# Punto de entrada del programa
if __name__ == "__main__":
    procesar_visitantes()