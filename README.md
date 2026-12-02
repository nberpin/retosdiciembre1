# 🐍 Retos de Python — Curso de iniciación

¡Bienvenido/a a la colección de retos de Python!

En este repositorio encontrarás **10 desafíos prácticos**, ordenados de menor a mayor dificultad. Cada reto plantea un problema que tendrás que resolver programando una función en Python y comprobando después tu solución con los tests incluidos.

## 🚀 Cómo realizar cada reto

1. Descarga el archivo `.py` del reto que vas a resolver.
2. Ábrelo con **Visual Studio Code**.
3. Lee el enunciado, que encontrarás al principio del archivo.
4. Localiza la función que debes implementar.
5. Sustituye `pass` por tu código. **No cambies el nombre de la función ni sus parámetros.**
6. Guarda el archivo.
7. Ejecuta el archivo desde la terminal integrada de Visual Studio Code:

   ```bash
   python reto_01_mensaje_secreto.py
   ```

8. Revisa los resultados de los tests. Si alguno falla, corrige tu código y vuelve a ejecutarlo.

> **Importante:** los tests forman parte de la comprobación del ejercicio. No modifiques los tests para conseguir que aparezcan como superados: modifica tu función para que produzca los resultados esperados.

---

## 📚 Índice de retos

| Nº | Reto | Contenidos principales | Archivo |
|---:|---|---|---|
| 1 | El mensaje secreto | Strings, variables, `upper()` y conversión a texto | [`reto_01_mensaje_secreto.py`](reto_01_mensaje_secreto.py) |
| 2 | Calculadora de tienda | Operaciones aritméticas, porcentajes y `round()` | [`reto_02_calculadora_tienda.py`](reto_02_calculadora_tienda.py) |
| 3 | Detector de tipos | Tipos de datos, `type()` y condicionales | [`reto_03_detector_tipos.py`](reto_03_detector_tipos.py) |
| 4 | Control de acceso | Comparaciones y operadores booleanos | [`reto_04_control_acceso.py`](reto_04_control_acceso.py) |
| 5 | Analizador de palabras | Strings, `lower()`, `len()` e índices | [`reto_05_analizador_palabras.py`](reto_05_analizador_palabras.py) |
| 6 | Control de inventario | Listas, índices y `if/elif/else` | [`reto_06_control_inventario.py`](reto_06_control_inventario.py) |
| 7 | Clasificador de puntuaciones | Condiciones y operadores de comparación | [`reto_07_clasificador_puntuaciones.py`](reto_07_clasificador_puntuaciones.py) |
| 8 | Recuento de puntos | Listas, `for`, condiciones y acumuladores | [`reto_08_recuento_puntos.py`](reto_08_recuento_puntos.py) |
| 9 | Código de seguridad | `while`, división entera y contadores | [`reto_09_codigo_seguridad.py`](reto_09_codigo_seguridad.py) |
| 10 | Informe de resultados | Listas, `for`, condiciones y acumuladores | [`reto_10_informe_resultados.py`](reto_10_informe_resultados.py) |

---

# 🧩 Enunciados y ejemplos

## Reto 1 — El mensaje secreto

### Enunciado

Crea una función `mensaje_usuario(nombre, edad)` que reciba un nombre y una edad y devuelva un saludo con este formato:

`Hola NOMBRE, tienes EDAD años.`

El nombre debe aparecer siempre en mayúsculas. Convierte la edad a texto para poder construir el mensaje.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `mensaje_usuario("Ana", 15)` | `"Hola ANA, tienes 15 años."` |
| `mensaje_usuario("leo", 20)` | `"Hola LEO, tienes 20 años."` |
| `mensaje_usuario("Python", 3)` | `"Hola PYTHON, tienes 3 años."` |

**Función que debes implementar:** `mensaje_usuario(nombre, edad)`

---

## Reto 2 — Calculadora de tienda

### Enunciado

Crea una función `precio_final(precio, unidades, descuento)` que reciba el precio de un producto, el número de unidades y un porcentaje de descuento.

La función debe calcular el importe total, aplicar el descuento y devolver el resultado redondeado a **dos decimales**.

### Ejemplos

| Entrada | Salida esperada |
|---|---:|
| `precio_final(10, 3, 10)` | `27.0` |
| `precio_final(2.5, 4, 0)` | `10.0` |
| `precio_final(19.99, 2, 15)` | `33.98` |
| `precio_final(100, 1, 25)` | `75.0` |

**Función que debes implementar:** `precio_final(precio, unidades, descuento)`

---

## Reto 3 — Detector de tipos

### Enunciado

Crea una función `detectar_dato(valor)` que reciba un valor y devuelva una etiqueta según su tipo:

- `"BOOLEANO"` si es un booleano.
- `"ENTERO"` si es un número entero.
- `"DECIMAL"` si es un número decimal.
- `"TEXTO"` si es una cadena de texto.

**Atención:** en Python, `bool` está relacionado con `int`. Comprueba primero si el valor es booleano para clasificarlo correctamente.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `detectar_dato(True)` | `"BOOLEANO"` |
| `detectar_dato(False)` | `"BOOLEANO"` |
| `detectar_dato(42)` | `"ENTERO"` |
| `detectar_dato(3.14)` | `"DECIMAL"` |
| `detectar_dato("Python")` | `"TEXTO"` |

**Función que debes implementar:** `detectar_dato(valor)`

---

## Reto 4 — Control de acceso

### Enunciado

Crea una función `validar_acceso(edad, aceptado)` que reciba la edad de una persona y un valor booleano que indique si ha aceptado las normas.

Devuelve `"ACCESO PERMITIDO"` únicamente cuando la persona tenga **16 años o más** y haya aceptado las normas.

En cualquier otro caso, devuelve `"ACCESO DENEGADO"`.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `validar_acceso(16, True)` | `"ACCESO PERMITIDO"` |
| `validar_acceso(15, True)` | `"ACCESO DENEGADO"` |
| `validar_acceso(18, False)` | `"ACCESO DENEGADO"` |
| `validar_acceso(30, True)` | `"ACCESO PERMITIDO"` |

**Función que debes implementar:** `validar_acceso(edad, aceptado)`

---

## Reto 5 — Analizador de palabras

### Enunciado

Crea una función `analizar_palabra(palabra)` que reciba una palabra y devuelva una cadena con cuatro partes separadas por el carácter `|`:

1. La palabra en minúsculas.
2. Su longitud.
3. Su primera letra.
4. Su última letra.

Puedes suponer que la palabra nunca está vacía.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `analizar_palabra("PYTHON")` | `"python\|6\|p\|n"` |
| `analizar_palabra("Moodle")` | `"moodle\|6\|m\|e"` |
| `analizar_palabra("Sol")` | `"sol\|3\|s\|l"` |

**Función que debes implementar:** `analizar_palabra(palabra)`

---

## Reto 6 — Control de inventario

### Enunciado

Crea una función `estado_inventario(cantidades)` que reciba una lista con cantidades de productos y examine **únicamente el último elemento**.

- Si vale `0`, devuelve `"AGOTADO"`.
- Si vale `1` o `2`, devuelve `"BAJO"`.
- Si es mayor que `2`, devuelve `"SUFICIENTE"`.

Puedes suponer que la lista tiene al menos un elemento.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `estado_inventario([5, 3, 0])` | `"AGOTADO"` |
| `estado_inventario([8, 2])` | `"BAJO"` |
| `estado_inventario([4, 7, 10])` | `"SUFICIENTE"` |
| `estado_inventario([9, 1])` | `"BAJO"` |

**Función que debes implementar:** `estado_inventario(cantidades)`

---

## Reto 7 — Clasificador de puntuaciones

### Enunciado

Crea una función `clasificar_puntuacion(puntos)` que clasifique una puntuación según estos intervalos:

- Menor que `50`: `"BRONCE"`.
- Desde `50` hasta menos de `80`: `"PLATA"`.
- Desde `80` hasta menos de `100`: `"ORO"`.
- `100` o más: `"PLATINO"`.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `clasificar_puntuacion(0)` | `"BRONCE"` |
| `clasificar_puntuacion(49)` | `"BRONCE"` |
| `clasificar_puntuacion(50)` | `"PLATA"` |
| `clasificar_puntuacion(79)` | `"PLATA"` |
| `clasificar_puntuacion(80)` | `"ORO"` |
| `clasificar_puntuacion(99)` | `"ORO"` |
| `clasificar_puntuacion(100)` | `"PLATINO"` |

**Función que debes implementar:** `clasificar_puntuacion(puntos)`

---

## Reto 8 — Recuento de puntos

### Enunciado

Crea una función `sumar_puntos(puntos)` que reciba una lista de puntuaciones y devuelva la suma de los valores que sean **mayores o iguales que `10`**.

Debes recorrer la lista con un bucle `for`.

Si ningún valor cumple la condición, devuelve `0`.

### Ejemplos

| Entrada | Salida esperada |
|---|---:|
| `sumar_puntos([4, 10, 15, 3])` | `25` |
| `sumar_puntos([10, 10, 10])` | `30` |
| `sumar_puntos([1, 2, 3])` | `0` |
| `sumar_puntos([])` | `0` |

**Función que debes implementar:** `sumar_puntos(puntos)`

---

## Reto 9 — Código de seguridad

### Enunciado

Crea una función `contar_cifras(numero)` que cuente cuántas cifras tiene un número entero positivo o cero.

Debes utilizar un bucle `while` y operaciones matemáticas.

**No puedes convertir el número a texto.**

Recuerda que el número `0` tiene una cifra.

### Ejemplos

| Entrada | Salida esperada |
|---|---:|
| `contar_cifras(7)` | `1` |
| `contar_cifras(3456)` | `4` |
| `contar_cifras(90000)` | `5` |
| `contar_cifras(0)` | `1` |
| `contar_cifras(1000000)` | `7` |

**Función que debes implementar:** `contar_cifras(numero)`

---

## Reto 10 — Informe de resultados

### Enunciado

Crea una función `informe_resultados(datos)` que reciba una lista de notas.

Debe recorrer la lista y calcular:

- Cuántas notas son aprobadas (mayores o iguales que `5`).
- La suma de todas las notas.

La función debe devolver una cadena con este formato:

`aprobados|suma`

La lista puede estar vacía.

### Ejemplos

| Entrada | Salida esperada |
|---|---|
| `informe_resultados([4, 5, 7, 2, 10])` | `"3\|28"` |
| `informe_resultados([5, 5])` | `"2\|10"` |
| `informe_resultados([])` | `"0\|0"` |
| `informe_resultados([1, 2, 3])` | `"0\|6"` |

**Función que debes implementar:** `informe_resultados(datos)`

---

## ✅ Antes de dar un reto por terminado

- [ ] He leído y comprendido el enunciado.
- [ ] He implementado la función con el nombre y los parámetros indicados.
- [ ] He guardado el archivo.
- [ ] He ejecutado el archivo Python.
- [ ] He comprobado que todos los tests se superan.
- [ ] He revisado que no he modificado los tests.
