"""RETO: EL MENSAJE SECRETO

ENUNCIADO:
Crea una función que reciba un nombre y una edad y devuelva un saludo
con este formato: "Hola NOMBRE, tienes EDAD años."
El nombre debe aparecer en mayúsculas. Convierte la edad a texto.

Función que debes implementar: mensaje_usuario(nombre, edad)
"""

def mensaje_usuario(nombre, edad):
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
        (mensaje_usuario("Ana", 15), "Hola ANA, tienes 15 años."),
        (mensaje_usuario("leo", 20), "Hola LEO, tienes 20 años."),
        (mensaje_usuario("Python", 3), "Hola PYTHON, tienes 3 años."),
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
