"""Трансформация дерева разбора и вычисление выражений."""

from __future__ import annotations

from lark import Transformer

MIN_ARGS_FOR_BINARY_OP = 2


class ConfigTransformer(Transformer):
    """Преобразует AST в объекты Python."""

    def start(self, items):
        """Возвращает корневой узел."""
        return items[0]

    def number(self, items):
        """Двоичные числа."""
        return int(items[0], 2)

    def string(self, items):
        """Строки в одинарных кавычках."""
        return items[0][1:-1]

    def array(self, items):
        """Массивы."""
        return list(items)

    def pair(self, items):
        """Пары ключ=значение."""
        return (items[0].value, items[1])

    def dictionary(self, items):
        """Словари."""
        return dict(items)

    def op_add(self, items):
        """Оператор сложения."""
        return "add"

    def op_sub(self, items):
        """Оператор вычитания."""
        return "sub"

    def op_mul(self, items):
        """Оператор умножения."""
        return "mul"

    def op_mod(self, items):
        """Оператор взятия остатка."""
        return "mod"

    def op_ord(self, items):
        """Оператор ord."""
        return "ord"

    def expression(self, items):
        """Вычисление префиксных выражений."""
        op = items[0]
        args = items[1:]

        if op == "ord":
            return ord(args[0])

        if len(args) < MIN_ARGS_FOR_BINARY_OP:
            raise ValueError(
                f"Оператор {op} требует хотя бы "
                f"{MIN_ARGS_FOR_BINARY_OP} аргумента"
            )

        result = args[0]
        for arg in args[1:]:
            if op == "add":
                result += arg
            elif op == "sub":
                result -= arg
            elif op == "mul":
                result *= arg
            elif op == "mod":
                result %= arg
        return result
