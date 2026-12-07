import pytest
from calc import operations as op
from calc.operations import DivisionByZero, NegativeSqrt


@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 8),
    (15.5, 2.7, 18.2),
    (-1, 1, 0),
])
def test_add(a, b, expected):
    assert op.add(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    (10, 4, 6),
    (100, 25, 75),
])
def test_sub(a, b, expected):
    assert op.sub(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    (7, 6, 42),
    (2.5, 4, 10),
])
def test_mul(a, b, expected):
    assert op.mul(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    (15, 3, 5),
    (22, 7, 3.142857142857143),
])
def test_div(a, b, expected):
    assert op.div(a, b) == pytest.approx(expected)

def test_div_by_zero():
    with pytest.raises(DivisionByZero):
        op.div(5, 0)

@pytest.mark.parametrize("a, b, expected", [
    (2, 8, 256),
    (3, 4, 81),
    (2, 0.5, pytest.approx(2 ** 0.5)),
])
def test_pow(a, b, expected):
    assert op.pow_(a, b) == pytest.approx(expected)

def test_pow_zero_negative():
    with pytest.raises(DivisionByZero):
        op.pow_(0, -1)

@pytest.mark.parametrize("a, expected", [
    (16, 4),
    (10, 3.1622776601683795),
    (0, 0),
])
def test_sqrt(a, expected):
    assert op.sqrt_(a) == pytest.approx(expected)

def test_sqrt_negative():
    with pytest.raises(NegativeSqrt):
        op.sqrt_(-4)