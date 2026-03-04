from python_app.utils import suma

def test_suma_5():
    assert suma(2, 3) == 5

def test_suma_0():
    assert suma(0, 5) == 5

def test_suma_neg():
    assert suma(-2, 3) == 1
