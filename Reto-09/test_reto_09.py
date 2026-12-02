from reto_09 import contar_cifras


def test_numero_de_varias_cifras():
    assert contar_cifras(58321) == 5


def test_numero_de_una_cifra():
    assert contar_cifras(7) == 1


def test_cero():
    assert contar_cifras(0) == 1


def test_numero_negativo():
    assert contar_cifras(-246) == 3
