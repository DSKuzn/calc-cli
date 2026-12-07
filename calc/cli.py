from sys import argv
from calc import operations as op
from calc import validation as val

help = """## Использование
```
calc <операция> <число1> [число2]
```

| Команда | Синонимы   | Пример          | Результат  |
|---------|------------|-----------------|------------|
| add     |            | `calc add 5 3`  | `8`        |
| sub     | subtract   | `calc sub 10 4` | `6`        |
| mul     | multiply   | `calc mul 7 6`  | `42`       |
| div     | divide     | `calc div 22 7` | `3.142857` |
| pow     | power      | `calc pow 2 8`  | `256`      |
| sqrt    |            | `calc sqrt 16`  | `4`        |"""

one_arg = {"sqrt" : [op.sqrt_, "корень"]}

two_arg = {
    "add":      [op.add, "сложение"],
    "sub":      [op.sub, "разность"],
    "subtract": [op.sub, "разность"],
    "mul":      [op.mul, "умножение"],
    "multiply": [op.mul, "умножение"],
    "div":      [op.div, "деление"],
    "divide":   [op.div, "деление"],
    "pow":      [op.pow_, "возведение в степень"],
    "power":    [op.pow_, "возведение в степень"]
}


def calculate(data: list[str]) -> float:
    name_func = data[1]
    if name_func in one_arg:
        arg = float(data[2])
        func = one_arg[name_func][0]
        return func(arg)
    elif name_func in two_arg:
        arg_1 = float(data[2])
        arg_2 = float(data[3])
        func = two_arg[name_func][0]
        return func(arg_1, arg_2)
    else:
        return "Ошибка: OOOOPS. Что то пошло не так."

def format_result(result: float):
    return f"{result:.6f}".rstrip("0").rstrip(".")


def main():
    try:
        val.valid_data(argv, one_arg, two_arg)
        result = calculate(argv)
        if abs(result) > op.BIG_RESULT:
            print('Предупреждение: "Результат может быть слишком большим"')
        print(format_result(result))
        
    except (val.ErrorCLI, op.CalcError) as e:
        print(f"Ошибка: {e}")
        print()
        print(help)
        print()



