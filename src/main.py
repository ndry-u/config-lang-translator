"""Транслятор конфигурационного языка в TOML."""

from __future__ import annotations

import argparse
import sys

from lark import Lark
from lark.exceptions import UnexpectedInput

from src.grammar import GRAMMAR
from src.transformer import ConfigTransformer


def format_value(val) -> str:
    """Форматирует значение для TOML."""
    if isinstance(val, str):
        return f'"{val}"'
    return str(val)


def dict_to_toml(data: dict, indent: int = 0) -> str:
    """Рекурсивно переводит словарь в строку TOML."""
    lines = []
    prefix = " " * indent
    for key, value in data.items():
        if isinstance(value, dict):
            lines.append(f"{prefix}[{key}]")
            lines.append(dict_to_toml(value, indent + 4))
        elif isinstance(value, list):
            items = ", ".join(format_value(v) for v in value)
            lines.append(f"{prefix}{key} = [ {items} ]")
        else:
            lines.append(f"{prefix}{key} = {format_value(value)}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """Точка входа."""
    parser = argparse.ArgumentParser(description="Транслятор в TOML")
    parser.add_argument("--input", required=True, help="Путь к файлу .conf")
    args = parser.parse_args(argv)

    try:
        with open(args.input, "r", encoding="utf-8-sig") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Файл не найден: {args.input}", file=sys.stderr)
        return 1

    lark_parser = Lark(GRAMMAR, parser="lalr")

    try:
        tree = lark_parser.parse(text)
        result = ConfigTransformer().transform(tree)
    except UnexpectedInput as error:
        line = error.line
        column = error.column
        print(
            f"Синтаксическая ошибка (строка {line}, столбец {column}):",
            file=sys.stderr,
        )
        print(error.get_context(text), file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    # Этот print выводит результат на экран
    print(dict_to_toml(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
