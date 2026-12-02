"""RETO: ANALIZADOR DE PALABRAS

ENUNCIADO:
Crea una función que reciba una palabra y devuelva una cadena con cuatro
partes separadas por "|": la palabra en minúsculas, su longitud, su primera
letra y su última letra. Puedes suponer que la palabra no está vacía.

Función que debes implementar: analizar_palabra(palabra)
"""

def analizar_palabra(palabra):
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
        (analizar_palabra("PYTHON"), "python|6|p|n"),
        (analizar_palabra("Moodle"), "moodle|6|m|e"),
        (analizar_palabra("Sol"), "sol|3|s|l"),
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
