import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),   
    (10, -5, 5)  
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5),  
    (9, 3, 3)    
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


def test_divide_by_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)

@pytest.mark.parametrize("n,expected", [
    (7, True),   
    (9, False)   
])
def test_is_prime_number(calc, n, expected):
    assert calc.is_prime_number(n) == expected
