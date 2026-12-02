"""RETO: INFORME DE RESULTADOS

ENUNCIADO:
Crea una función que reciba una lista de notas. Debe recorrerla y calcular
cuántas notas son aprobadas (mayores o iguales que 5) y la suma de todas
las notas. Devuelve una cadena con el formato "aprobados|suma".
La lista puede estar vacía.

Función que debes implementar: informe_resultados(datos)
"""

def informe_resultados(datos):
    # Escribe tu solución aquí
    pass

# ============================================================
# TESTS DEL RETO
# Ejecuta este archivo para comprobar tu solución.
# Si todos los tests son correctos, aparecerá: "Todos los tests superados".
# ============================================================

def ejecutar_tests():
    total = 0
    errores = 0
    resultados = [
        (informe_resultados([4, 5, 7, 2, 10]), "3|28"),
        (informe_resultados([5, 5]), "2|10"),
        (informe_resultados([]), "0|0"),
        (informe_resultados([1, 2, 3]), "0|6"),
    ]
    for obtenido, esperado in resultados:
        total += 1
        if obtenido == esperado:
            print(f"OK: resultado = {obtenido!r}")
        else:
            errores += 1
            print(f"ERROR: esperado {esperado!r}, obtenido {obtenido!r}")
    print(f"\\nResultado: {total - errores}/{total} tests superados.")
    if errores == 0:
        print("Todos los tests superados.")

if __name__ == "__main__":
    ejecutar_tests()
