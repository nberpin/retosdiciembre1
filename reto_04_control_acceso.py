"""RETO: CONTROL DE ACCESO

ENUNCIADO:
Crea una función que reciba la edad y un booleano que indique si se han
aceptado las normas. Devuelve "ACCESO PERMITIDO" únicamente si la persona
tiene 16 años o más Y ha aceptado las normas. En otro caso, devuelve
"ACCESO DENEGADO".

Función que debes implementar: validar_acceso(edad, aceptado)
"""

def validar_acceso(edad, aceptado):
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
        (validar_acceso(16, True), "ACCESO PERMITIDO"),
        (validar_acceso(15, True), "ACCESO DENEGADO"),
        (validar_acceso(18, False), "ACCESO DENEGADO"),
        (validar_acceso(30, True), "ACCESO PERMITIDO"),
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
