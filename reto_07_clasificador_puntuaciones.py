"""RETO: CLASIFICADOR DE PUNTUACIONES

ENUNCIADO:
Crea una función que clasifique una puntuación:
- Menor que 50: "BRONCE".
- Desde 50 hasta menos de 80: "PLATA".
- Desde 80 hasta menos de 100: "ORO".
- 100 o más: "PLATINO".

Función que debes implementar: clasificar_puntuacion(puntos)
"""

def clasificar_puntuacion(puntos):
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
        (clasificar_puntuacion(0), "BRONCE"),
        (clasificar_puntuacion(49), "BRONCE"),
        (clasificar_puntuacion(50), "PLATA"),
        (clasificar_puntuacion(79), "PLATA"),
        (clasificar_puntuacion(80), "ORO"),
        (clasificar_puntuacion(99), "ORO"),
        (clasificar_puntuacion(100), "PLATINO"),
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
