"""Трансформация дерева разбора и вычисление выражений."""

from __future__ import annotations

from lark import Transformer


class ConfigTransformer(Transformer):
    """Преобразует AST в объекты Python."""

    def start(self, items):
        return items[0]

    def number(self, items):
        return int(items[0], 2)

    def string(self, items):
        return items[0][1:-1]

    def array(self, items):
        return list(items)

    def pair(self, items):
        return (items[0].value, items[1])

    def dictionary(self, items):
        return dict(items)

    def op_add(self, items):
        return "add"

    def op_sub(self, items):
        return "sub"

    def op_mul(self, items):
        return "mul"

    def op_mod(self, items):
        return "mod"

    def op_ord(self, items):
        return "ord"

    def expression(self, items):
        op = items[0]
        args = items[1:]

        if op == "ord":
            return ord(args[0])

        if len(args) < 2:
            raise ValueError(f"Оператор {op} требует хотя бы 2 аргумента")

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
