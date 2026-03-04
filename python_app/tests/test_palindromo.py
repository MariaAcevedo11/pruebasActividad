from python_app.palindromo import es_palindromo

# pruebas para la función es_palindromo

def test_es_palindromo_radar():
    assert es_palindromo("Radar")

def test_es_palindromo_anita():
    assert es_palindromo("anita lava la tina")

def test_es_palindromo_python():
    assert not es_palindromo("python")

def test_es_palindromo_vacio():
    assert es_palindromo("")
