"""RETO: CALCULADORA DE TIENDA

ENUNCIADO:
Crea una función que reciba el precio de un producto, el número de unidades
y un porcentaje de descuento. Calcula el importe total, aplica el descuento
y devuelve el resultado redondeado a dos decimales.

Función que debes implementar: precio_final(precio, unidades, descuento)
"""

def precio_final(precio, unidades, descuento):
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
        (precio_final(10, 3, 10), 27.0),
        (precio_final(2.5, 4, 0), 10.0),
        (precio_final(19.99, 2, 15), 33.98),
        (precio_final(100, 1, 25), 75.0),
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
