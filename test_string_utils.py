import pytest
from string_utils import StringUtils


string_utils = StringUtils()


@pytest.mark.positive  # позитивные проверки
@pytest.mark.parametrize("input_str, expected", [
    ("мир", "Мир"),  # делает первую букву заглавной
    ("123", "123"),  # числа как строка
    ("миру мир", "Миру мир"),
    ("1 сентября 2026", "1 сентября 2026")  # строка с пробелами
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.parametrize("input_str, symbol, expected", [
    ("Школа", "л", True),  # нахождение символа
    ("Земля", "Э", False),  # нет такого символа
])
def test_contains_positive(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


@pytest.mark.parametrize("input_str, expected", [
    (" Мир", "Мир"),  # убирает пробел перед словом
    (" 123", "123"),
    (" ", ""),
    ("", "")
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.parametrize("input_str, symbol, expected", [
    ("school", "h", "scool"),
    ("Moloko", "o", "Mlk")
])
def test_delete_positive(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected


@pytest.mark.negative  # негативные проверки
@pytest.mark.parametrize("invalid_input", [
    (None),  # передача None
    (123),  # передача числа
    (" мир"),  # пробел перед словом - буква не станет заглавной
])
def test_capitalize_negative(invalid_input):
    if invalid_input is None or not isinstance(invalid_input, str):
        with pytest. raises(AttributeError):
            string_utils.capitalize(invalid_input)
    else:
        assert string_utils.capitalize(invalid_input) == invalid_input


@pytest.mark.parametrize("input_str, symbol, expected", [
    ("", "", True),  # пустая строка
    (" ", " ", True),  # строка с пробелом
    ("Семья", "", True)  # пустой искомый символ
])
def test_contains_negative(input_str, symbol, expected):
    assert string_utils.contains(input_str, symbol) == expected


@pytest.mark.parametrize("input_data", [
    (None),
    (123),
    ([])
])
def test_trim_negative_types(input_data):
    with pytest.raises(AttributeError):
        string_utils.trim(input_data)


@pytest.mark.parametrize("input_str, symbol, expected", [
    ("", "h", ""),  # пустая строка
    ("Moloko", "", "Moloko")  # удаление пустоц строки
])
def test_delete_negative(input_str, symbol, expected):
    assert string_utils.delete_symbol(input_str, symbol) == expected
