"""RETO: DETECTOR DE TIPOS

ENUNCIADO:
Crea una función que reciba un valor y devuelva una etiqueta según su tipo:
"BOOLEANO" si es booleano, "ENTERO" si es entero, "DECIMAL" si es decimal
y "TEXTO" si es una cadena. Comprueba bool antes que int.

Función que debes implementar: detectar_dato(valor)
"""

def detectar_dato(valor):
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
        (detectar_dato(True), "BOOLEANO"),
        (detectar_dato(False), "BOOLEANO"),
        (detectar_dato(42), "ENTERO"),
        (detectar_dato(3.14), "DECIMAL"),
        (detectar_dato("Python"), "TEXTO"),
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
