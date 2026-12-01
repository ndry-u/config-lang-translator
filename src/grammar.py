"""Грамматика учебного конфигурационного языка."""

GRAMMAR = r"""
    start: value

    ?value: number
          | string
          | array
          | dictionary
          | expression
          | NAME

    number: NUMBER
    string: STRING

    array: "[" value* "]"

    dictionary: "struct" "{" (pair ("," pair)*)? "}"
    pair: NAME "=" value

    expression: "." "(" operator value+ ")"
    ?operator: "+" -> op_add
             | "-" -> op_sub
             | "*" -> op_mul
             | "mod" -> op_mod
             | "ord" -> op_ord

    NAME: /[a-zA-Z][a-zA-Z0-9]*/
    NUMBER: /0[bB][01]+/
    STRING: /'[^']*'/

    %import common.WS
    %ignore WS
    %ignore /;[^\n]*/
    %ignore /<#(?s:.*?)#>/
"""
