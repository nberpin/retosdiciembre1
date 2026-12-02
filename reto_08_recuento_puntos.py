"""RETO: RECUENTO DE PUNTOS

ENUNCIADO:
Crea una función que reciba una lista de puntuaciones y devuelva la suma
de los valores mayores o iguales que 10. Debes recorrer la lista con un
bucle for. Si ningún valor cumple la condición, devuelve 0.

Función que debes implementar: sumar_puntos(puntos)
"""

def sumar_puntos(puntos):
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
        (sumar_puntos([4, 10, 15, 3]), 25),
        (sumar_puntos([10, 10, 10]), 30),
        (sumar_puntos([1, 2, 3]), 0),
        (sumar_puntos([]), 0),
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
