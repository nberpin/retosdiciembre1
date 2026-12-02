from reto_03 import detectar_dato


def test_booleano():
    assert detectar_dato(True) == 'BOOLEANO'
    assert detectar_dato(False) == 'BOOLEANO'


def test_entero():
    assert detectar_dato(42) == 'ENTERO'


def test_decimal():
    assert detectar_dato(3.14) == 'DECIMAL'


def test_texto():
    assert detectar_dato('Python') == 'TEXTO'
