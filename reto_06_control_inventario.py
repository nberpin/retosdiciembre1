"""RETO: CONTROL DE INVENTARIO

ENUNCIADO:
Crea una función que reciba una lista con cantidades de productos y examine
únicamente el último elemento. Si vale 0, devuelve "AGOTADO"; si vale 1 o 2,
devuelve "BAJO"; y si es mayor que 2, devuelve "SUFICIENTE".
Puedes suponer que la lista tiene al menos un elemento.

Función que debes implementar: estado_inventario(cantidades)
"""

def estado_inventario(cantidades):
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
        (estado_inventario([5, 3, 0]), "AGOTADO"),
        (estado_inventario([8, 2]), "BAJO"),
        (estado_inventario([4, 7, 10]), "SUFICIENTE"),
        (estado_inventario([9, 1]), "BAJO"),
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
