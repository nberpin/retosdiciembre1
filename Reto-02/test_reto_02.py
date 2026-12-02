from reto_02 import precio_final


def test_descuento_del_diez_por_ciento():
    assert precio_final(10, 3, 10) == 27.0


def test_sin_descuento():
    assert precio_final(2.5, 4, 0) == 10.0


def test_precio_con_decimales():
    assert precio_final(19.99, 2, 15) == 33.98


def test_descuento_del_veinticinco_por_ciento():
    assert precio_final(100, 1, 25) == 75.0
