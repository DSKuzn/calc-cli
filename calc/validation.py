class ErrorCLI(Exception):
    pass

class IncorrectData(ErrorCLI):
    """Неверно введены данные"""
    pass

class InvalidArgument(ErrorCLI):
    """Невено введен аргумент"""
    pass

class UnknownOperation(ErrorCLI):
    """Неизвестная команда"""
    pass


def valid_operashons(data: list[str], dict_one: dict, dict_two: dict) -> None:
    s = data[1]
    if (s not in dict_one) and (s not in dict_two):
        raise UnknownOperation(f"Неизвестная операция: {s}")

def valid_args(data: list[str], dict_one: dict, dict_two: dict) -> None:
    if len(data) == 3:
        if data[1] in dict_two:
            raise IncorrectData(f'Недостаточно аргументов для операции "{dict_two[data[1]][1]}"')
    elif len(data) > 4:
        raise IncorrectData(f'Не верное колличество аргументов для операции "{dict_two[data[1]][1]}"')
    elif len(data) == 4 :
        pass
    else:
        raise Exception("Вы ввели какую-то хуйню")

def valid_numbers(data: list[str]) -> None:
    for i in data[2:]:
        try:
            isinstance(float(i), float)
        except ValueError:
            raise InvalidArgument(f'Некорректное число: {i}')

def valid_data(data: list[str], dict_one: dict, dict_two: dict ) -> None:
    try:
        valid_operashons(data, dict_one, dict_two)
        valid_args(data, dict_one, dict_two)
        valid_numbers(data)
    except Exception as e:
        raise e