from reto_01 import mensaje_usuario


def test_nombre_en_mayusculas():
    assert mensaje_usuario('Ana', 15) == 'Hola ANA, tienes 15 años.'


def test_otro_nombre_y_edad():
    assert mensaje_usuario('leo', 20) == 'Hola LEO, tienes 20 años.'
