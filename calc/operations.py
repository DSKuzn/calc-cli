BIG_RESULT = 10 ** 15

class CalcError(Exception):
    pass

class DivisionByZero(CalcError):
    pass

class NegativeSqrt(CalcError):
    pass


def add(a: float, b: float) -> float:
    return a + b

def sub(a: float, b: float) -> float:
    return a - b

def mul(a: float, b: float) -> float:
    return a * b

def div(a: float, b: float) -> float:
    if b == 0:
        raise DivisionByZero("Деление на ноль запрещено в нашем измерении")
    return a / b

def pow_(a: float, b: float) -> float:
    if a == 0 and b < 0:
        raise DivisionByZero("Деление на ноль запрещено в нашем измерении")
    return a ** b

def sqrt_(a: float, b=None) -> float:
    if a < 0:
        raise NegativeSqrt("Нельзя извлечь корень отрицательного числа в нашем измерении")
    return a ** 0.5