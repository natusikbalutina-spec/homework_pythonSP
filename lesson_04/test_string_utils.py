import pytest
from string_utils import StringUtils


string_utils = StringUtils()


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
    ("a", "A"),
    ("привет", "Привет"),
    ("sKyPrO", "Skypro"),
    ("SKYPRO", "Skypro"),
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),
    (" skypro", " skypro"),
    ("@skypro", "@skypro"),
    ("\nskypro", "\nSkypro"),
    ("123", "123"),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("   skypro", "skypro"),
    ("  hello world", "hello world"),
    ("   python", "python"),
    (" skypro", "skypro"),
    ("          skypro", "skypro"),
    ("   привет", "привет"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "skypro"),
    ("", ""),
    ("   ", ""),
    ("hello   world", "hello   world"),
    ("   hello   world   ", "hello   world   "),
    ("\t   skypro", "\t   skypro"),
    ("   123abc", "123abc"),
    ("   @skypro", "@skypro"),
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "S", True),
    ("SkyPro", "k", True),
    ("SkyPro", "o", True),
    ("hello world", "o", True),
    ("abc123", "1", True),
    ("hello@world", "@", True),
    ("Привет", "П", True),
    ("SkyPro", "Pro", True),
    ("test", "t", True),
    ("Mississippi", "s", True),
])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "U", False),
    ("SkyPro", "x", False),
    ("", "a", False),
    ("SkyPro", "s", False),
    ("SkyPro", "ABC", False),
    ("hello", "x", False),
    ("123", "a", False),
    ("test", "p", False),
])
def test_contains_negative(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("test", "t", "es"),
    ("Mississippi", "s", "Miiippi"),
    ("Hello World", " ", "HelloWorld"),
    ("abc123def", "123", "abcdef"),
    ("hello@world@!", "@", "helloworld!"),
    ("aaaaa", "a", ""),
    ("abc", "abc", ""),
    ("Привет мир", "ри", "Пвет мр"),
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "x", "SkyPro"),
    ("SkyPro", "p", "SkyPro"),
    ("", "a", ""),
    ("SkyPro", "", "SkyPro"),
    ("test", "z", "test"),
    ("Hello World", "x", "Hello World"),
    ("abc", "d", "abc"),
    ("123", "a", "123"),
    ("SkyPro", "kY", "SkyPro"),
])
def test_delete_symbol_negative(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.parametrize("string, symbol, expected", [
    ("", "", ""),
    ("a", "a", ""),
    ("   ", " ", ""),
])
def test_delete_symbol_edge_cases(string, symbol, expected):
    """Тест граничных случаев для delete_symbol"""
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.parametrize("input_str", [
    None,
    123,
    ["list"],
    {"key": "value"}
])
def test_capitalize_invalid_input(input_str):
    """Тест на некорректные типы данных для capitalize"""
    with pytest.raises(AttributeError):
        string_utils.capitalize(input_str)


@pytest.mark.parametrize("input_str", [
    None,
    123,
    ["list"]
])
def test_trim_invalid_input(input_str):
    """Тест на некорректные типы данных для trim"""
    with pytest.raises(AttributeError):
        string_utils.trim(input_str)
