"""Тесты для транслятора конфигурационного языка."""

import pytest
from lark import Lark

from src.grammar import GRAMMAR
from src.transformer import ConfigTransformer

EXPECTED_SUM = 5
EXPECTED_MOD = 1
EXPECTED_ORD = 65
EXPECTED_TWO_COMMANDS = 2


@pytest.fixture
def parser():
    """Создает парсер."""
    return Lark(GRAMMAR, parser="lalr")


@pytest.fixture
def transformer():
    """Создает трансформер."""
    return ConfigTransformer()


def test_number(parser, transformer):
    """Проверяет двоичные числа."""
    tree = parser.parse("0b101")
    assert transformer.transform(tree) == EXPECTED_SUM


def test_string(parser, transformer):
    """Проверяет строки."""
    tree = parser.parse("'Hello World'")
    assert transformer.transform(tree) == "Hello World"


def test_array(parser, transformer):
    """Проверяет массивы."""
    tree = parser.parse("[ 0b1 0b10 'text' ]")
    assert transformer.transform(tree) == [1, 2, "text"]


def test_dictionary(parser, transformer):
    """Проверяет словари."""
    tree = parser.parse("struct { a = 0b1, b = 'test' }")
    assert transformer.transform(tree) == {"a": 1, "b": "test"}


def test_math_expression(parser, transformer):
    """Проверяет сложение."""
    tree = parser.parse(". (+ 0b10 0b11)")
    assert transformer.transform(tree) == EXPECTED_SUM


def test_mod_expression(parser, transformer):
    """Проверяет взятие остатка."""
    tree = parser.parse(". (mod 0b1010 0b11)")
    assert transformer.transform(tree) == EXPECTED_MOD


def test_ord_expression(parser, transformer):
    """Проверяет функцию ord."""
    tree = parser.parse(". (ord 'A')")
    assert transformer.transform(tree) == EXPECTED_ORD
