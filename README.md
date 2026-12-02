# 🐍 Curso Python: 10 retos con pytest y uv

¡Bienvenido/a a la colección de retos de Python!

En este proyecto encontrarás **10 retos prácticos**, ordenados de menor a mayor dificultad. En cada reto tendrás que completar una función en Python y comprobar tu solución mediante pruebas automáticas con **pytest**.

Utilizaremos **uv** para gestionar el entorno virtual y las dependencias del proyecto. El profesor facilitará el archivo `pyproject.toml`; **el alumnado no tiene que crearlo ni modificarlo**.

---

## 1. Preparar el ordenador

Necesitas tener instalados:

- Python.
- [uv](https://docs.astral.sh/uv/).
- Visual Studio Code.
- La extensión Python de Microsoft para Visual Studio Code.

Comprueba que Python y uv están disponibles desde una terminal:

```bash
python --version
uv --version
```

En algunos equipos puede ser necesario utilizar `py --version` o `python3 --version`.

---

## 2. Descargar y abrir el proyecto

1. Descarga el repositorio de GitHub o clónalo siguiendo las indicaciones del profesor.
2. Descomprime el proyecto si lo has descargado como ZIP.
3. Abre Visual Studio Code.
4. Selecciona **Archivo → Abrir carpeta** y abre la carpeta principal del proyecto, aquella en la que se encuentra `pyproject.toml`.
5. Abre una terminal integrada desde **Terminal → Nueva terminal**.

Es importante abrir la carpeta principal del proyecto y no solamente una carpeta de reto.

---

## 3. Preparar el entorno con uv

En la terminal, situado en la carpeta principal del proyecto, ejecuta:

```bash
uv sync
```

Este comando prepara el entorno virtual del proyecto (carpeta `.venv`) e instala las dependencias declaradas en `pyproject.toml`, incluida pytest si está declarada allí.

Si el profesor actualiza las dependencias o facilita un nuevo archivo de bloqueo `uv.lock`, vuelve a ejecutar:

```bash
uv sync
```

**No necesitas activar manualmente el entorno virtual.** Utilizaremos `uv run` para ejecutar los comandos dentro del entorno del proyecto.

---

## 4. Estructura de los retos

Cada reto está organizado en su propia carpeta:

```text
Curso-Python/
├── pyproject.toml
├── uv.lock
├── README.md
├── Reto-01/
│   ├── enunciado.md
│   ├── reto_01.py
│   └── test_reto_01.py
├── Reto-02/
│   ├── enunciado.md
│   ├── reto_02.py
│   └── test_reto_02.py
...
└── Reto-10/
    ├── enunciado.md
    ├── reto_10.py
    └── test_reto_10.py
```

En cada carpeta encontrarás:

- **`enunciado.md`**: explica el problema y lo que debe hacer la función.
- **`reto_XX.py`**: contiene la función que tienes que completar.
- **`test_reto_XX.py`**: contiene los tests que comprobarán tu solución. No debes modificar este archivo.

---

## 5. Cómo resolver cada reto

1. Abre el archivo `enunciado.md` y lee la tarea.
2. Abre `reto_XX.py`.
3. Localiza la función que debes implementar.
4. Sustituye `pass` por tu código.
5. No cambies el nombre de la función ni sus parámetros: los tests los utilizan para llamar a tu solución.
6. Guarda los cambios con `Ctrl + S`.
7. Ejecuta los tests correspondientes.

---

## 6. Ejecutar los tests con pytest

### Comprobar un reto concreto

Desde la carpeta principal del proyecto, ejecuta, por ejemplo, para el Reto 01:

```bash
uv run pytest Reto-01 -v
```

Para otro reto, cambia el nombre de la carpeta:

```bash
uv run pytest Reto-02 -v
```

### Ejecutar todos los tests

Desde la carpeta principal del proyecto:

```bash
uv run pytest -v
```

Pytest buscará los archivos de pruebas del proyecto y ejecutará los tests que encuentre.

---

## 7. Interpretar los resultados

- **`PASSED`**: la prueba se ha superado. Tu función ha devuelto el resultado esperado.
- **`FAILED`**: la función se ha ejecutado, pero el resultado no coincide con el esperado. Revisa tu código y vuelve a intentarlo.
- **`ERROR`**: se ha producido un problema al importar o ejecutar el test. Lee el mensaje de error; puede indicar un nombre de función incorrecto, un error de sintaxis o un problema de configuración.

Cuando corrijas tu función, guarda el archivo y vuelve a ejecutar pytest.

---

## 8. Normas de trabajo

1. No modifiques los archivos `test_reto_XX.py`.
2. No cambies el nombre de la función ni sus parámetros.
3. No elimines los casos de prueba.
4. Resuelve el ejercicio en el archivo `reto_XX.py`.
5. Si un test falla, corrige tu solución; no cambies el test para que aparezca como superado.
6. Guarda tus cambios y sigue las indicaciones del profesor para entregar el trabajo en GitHub.

> **Importante:** los tests incluidos en este proyecto son visibles para el alumnado. Sirven para practicar y comprobar el funcionamiento de las soluciones. En una evaluación con pruebas ocultas, el profesor utilizará tests privados que no se distribuirán en el repositorio del alumnado.

---

## 9. Índice de retos

| Nº | Reto | Contenidos principales |
|---:|---|---|
| 1 | Mensaje secreto | Variables, cadenas de texto y mayúsculas |
| 2 | Precio con descuento | Operaciones aritméticas, porcentajes y redondeo |
| 3 | Detectar el tipo de dato | Tipos de datos y condicionales |
| 4 | Validar el acceso | Comparaciones y operadores booleanos |
| 5 | Analizar una palabra | Cadenas, longitud e índices |
| 6 | Estado del inventario | Listas, índices y condicionales |
| 7 | Clasificar una puntuación | Condiciones y rangos numéricos |
| 8 | Sumar puntos válidos | Listas, `for` y acumuladores |
| 9 | Contar cifras | `while` y operaciones numéricas |
| 10 | Informe de resultados | Listas, recorridos y acumuladores |

¡Mucho ánimo y a programar!
