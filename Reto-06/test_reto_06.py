from reto_06 import estado_inventario


def test_agotado():
    assert estado_inventario([8, 4, 0]) == 'AGOTADO'


def test_bajo():
    assert estado_inventario([8, 4, 2]) == 'BAJO'


def test_suficiente():
    assert estado_inventario([8, 4, 3]) == 'SUFICIENTE'
