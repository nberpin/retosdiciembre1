from reto_07 import clasificar_puntuacion


def test_bronce():
    assert clasificar_puntuacion(49) == 'BRONCE'


def test_plata():
    assert clasificar_puntuacion(50) == 'PLATA'
    assert clasificar_puntuacion(79) == 'PLATA'


def test_oro():
    assert clasificar_puntuacion(80) == 'ORO'
    assert clasificar_puntuacion(99) == 'ORO'


def test_platino():
    assert clasificar_puntuacion(100) == 'PLATINO'
