"""RETO: CÓDIGO DE SEGURIDAD

ENUNCIADO:
Crea una función que cuente cuántas cifras tiene un número entero positivo
o cero. Debes utilizar un bucle while y operaciones matemáticas. No puedes
convertir el número a texto. Recuerda que el número 0 tiene una cifra.

Función que debes implementar: contar_cifras(numero)
"""

def contar_cifras(numero):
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
        (contar_cifras(7), 1),
        (contar_cifras(3456), 4),
        (contar_cifras(90000), 5),
        (contar_cifras(0), 1),
        (contar_cifras(1000000), 7),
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
