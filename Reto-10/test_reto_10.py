from reto_10 import informe_resultados


def test_aprobados_y_suma():
    assert informe_resultados([4, 5, 7, 3, 9]) == '3|28'


def test_sin_aprobados():
    assert informe_resultados([1, 2, 4]) == '0|7'


def test_lista_vacia():
    assert informe_resultados([]) == '0|0'
