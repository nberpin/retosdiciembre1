from reto_05 import analizar_palabra


def test_palabra_normal():
    assert analizar_palabra('Python') == 'python|6|p|n'


def test_una_letra():
    assert analizar_palabra('A') == 'a|1|a|a'
