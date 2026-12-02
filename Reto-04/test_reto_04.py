from reto_04 import validar_acceso


def test_cumple_las_dos_condiciones():
    assert validar_acceso(16, True) == 'PERMITIDO'


def test_menor_de_edad_requerida():
    assert validar_acceso(15, True) == 'DENEGADO'


def test_no_ha_aceptado():
    assert validar_acceso(18, False) == 'DENEGADO'
