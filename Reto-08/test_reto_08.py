from reto_08 import sumar_puntos


def test_suma_solo_los_mayores_o_iguales_a_diez():
    assert sumar_puntos([5, 10, 15, 3, 20]) == 45


def test_lista_sin_puntos_validos():
    assert sumar_puntos([1, 2, 9]) == 0


def test_lista_vacia():
    assert sumar_puntos([]) == 0
