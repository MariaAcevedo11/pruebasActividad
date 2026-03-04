import pytest

from palindromo import es_palindromo
from utils import suma

def test_ejemplo_siembra():
    assert True

# pruebas para la función es_palindromo

def test_es_palindromo():
    assert es_palindromo("radar") is True
    assert es_palindromo("anita lava la tina") is True
    assert es_palindromo("") is True
    assert es_palindromo("Radar") is True

def test_no_es_palindromo():
    with pytest.raises(ValueError):
        es_palindromo("sapa")

# pruebas para la función suma

def test_suma():
    assert suma(2, 3) == 5
    assert suma(0, 5) == 5
    assert suma(-2, 3) == 1

