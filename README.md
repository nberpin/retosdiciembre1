# Curso Python: 10 retos con pytest

Cada reto está en su propia carpeta. El alumno debe completar la función del archivo `reto_XX.py`.
Los tests están separados en `test_reto_XX.py` y se ejecutan con **pytest**.

## 1. Preparación

Se recomienda abrir la carpeta raíz del proyecto en Visual Studio Code y abrir un terminal integrado.

Comprueba que Python está instalado:

```bash
python --version
```

Instala pytest:

```bash
python -m pip install pytest
```

También puedes instalar las dependencias del proyecto:

```bash
python -m pip install -r requirements.txt
```

## 2. Ejecutar los tests de un reto

Entra en la carpeta del reto. Por ejemplo:

```bash
cd Reto-01
python -m pytest -v
```

Repite el proceso para cada carpeta.

## 3. Ejecutar todos los retos

Desde la carpeta raíz del proyecto:

```bash
python -m pytest -v
```

Pytest buscará automáticamente los archivos cuyo nombre empiece por `test_` y ejecutará las pruebas.

## 4. Interpretar el resultado

- `PASSED`: la prueba se ha superado.
- `FAILED`: la función no produce el resultado esperado.
- `ERROR`: ha ocurrido un problema al importar o ejecutar el test.

## 5. Estructura

```text
Curso-Python/
├── README.md
├── requirements.txt
├── Reto-01/
│   ├── enunciado.md
│   ├── reto_01.py
│   └── test_reto_01.py
...
└── Reto-10/
    ├── enunciado.md
    ├── reto_10.py
    └── test_reto_10.py
```

## 6. Recomendaciones

1. Lee `enunciado.md`.
2. Abre `reto_XX.py` e implementa la función indicada.
3. No modifiques el archivo `test_reto_XX.py`.
4. Ejecuta pytest y corrige tu código hasta superar todas las pruebas.
5. Cuando termines, guarda los cambios y súbelos a GitHub si el trabajo se entrega mediante un repositorio.

> Nota para el profesorado: estos tests son visibles para el alumnado si se distribuye el repositorio completo. Para una evaluación con pruebas ocultas, conserva los tests en un repositorio o entorno privado y distribuye al alumnado únicamente los enunciados y archivos de inicio.
