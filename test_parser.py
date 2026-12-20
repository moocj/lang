from parser import parse, Parser
from lexer import tokenize
import pytest 

def parse_single_statement(source):
    program = parse(tokenize(source))
    assert program["kind"] == "PROGRAM"
    assert len(program["statements"]) == 1
    return program["statements"][0]

def test_parser_on_empty_does_nothing():
    parsed = parse(tokenize(""))
    assert parsed == {"kind": "PROGRAM", "statements": []}

def test_parser_on_missing_print_raises():
    with pytest.raises(ValueError):
        parse(tokenize("1"))

def test_parser_on_missing_token_raises():
    with pytest.raises(ValueError):
        parse(tokenize("print("))

def test_parser_on_print_returns_tree():
    parsed = parse_single_statement("print(12);")
    assert parsed == {'kind': 'PRINT_STATEMENT', 'value': {'kind': 'INTEGER', 'text': '12'}}

def test_parser_on_extra_tokens_raises():
    with pytest.raises(ValueError):
        parse(tokenize("print(12);1"))
    
def test_parser_add():
    parsed = parse_single_statement("print(2 + 3);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "ADD",
            "left": {"kind": "INTEGER", "text": "2"},
            "right": {"kind": "INTEGER", "text": "3"},
        },
    }

def test_parse_consume():
    parser = Parser(tokenize("print(2);"))
    # consume the print and the lparen 
    print_token = parser.consume("PRINT")

    assert print_token["kind"] == "PRINT"

    lparen_token = parser.consume("LEFT_PAREN") 

    assert lparen_token["kind"] == "LEFT_PAREN"

    assert parser.position == 2

def test_parse_add_multiple():
    parsed = parse_single_statement("print(1 + 2 + 3);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "ADD",
            "left": {
                    "kind": "ADD",
                    "left": {"kind": "INTEGER", "text": "1"},
                    "right": {"kind": "INTEGER", "text": "2"},
            },
            "right": {"kind": "INTEGER", "text": "3"},
        },
    }

def test_parse_minus_multiple():
    parsed = parse_single_statement("print(3 - 2 - 1);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "SUBTRACT",
            "left": {
                    "kind": "SUBTRACT",
                    "left": {"kind": "INTEGER", "text": "3"},
                    "right": {"kind": "INTEGER", "text": "2"},
            },
            "right": {"kind": "INTEGER", "text": "1"},
        },
    }

def test_parse_star_precedence():
    parsed = parse_single_statement("print(2 + 3 * 4);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "ADD",
            "left": {"kind": "INTEGER", "text": "2"},
            "right": {
                    "kind": "MULTIPLY",
                    "left": {"kind": "INTEGER", "text": "3"},
                    "right": {"kind": "INTEGER", "text": "4"},
            },
        },
    }

def test_parse_brackets_precedence():
    parsed = parse_single_statement("print((2 + 3) * 4);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "MULTIPLY",
            "left": {
                    "kind": "ADD",
                    "left": {"kind": "INTEGER", "text": "2"},
                    "right": {"kind": "INTEGER", "text": "3"},
            },
            "right": {"kind": "INTEGER", "text": "4"},
        },
    }

def test_parse_float():
    parsed = parse_single_statement("print(12.5);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {"kind": "FLOAT", "text": "12.5"}
    }

def test_parse_division():
    parsed = parse_single_statement("print(3/2);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "DIVIDE",
            "left": {"kind": "INTEGER", "text": "3"},
            "right": {"kind": "INTEGER", "text": "2"},
        },
    }

def test_parse_negative_number():
    parsed = parse_single_statement("print(-2 + 3);")
    assert parsed == {
        "kind": "PRINT_STATEMENT",
        "value": {
            "kind": "ADD",
            "left": {"kind": "NEGATE", "operand": {"kind": "INTEGER", "text": "2"}},
            "right": {"kind": "INTEGER", "text": "3"},
        },
    }

def test_parse_multiple_prints():
    parsed = parse(tokenize("print(1); print(2);"))
    assert parsed == {
        "kind": "PROGRAM",
        "statements": [
            {
            "kind": "PRINT_STATEMENT",
            "value": {"kind": "INTEGER", "text": "1"},
            },
            {
                "kind": "PRINT_STATEMENT",
            "value": {"kind": "INTEGER", "text": "2"},
            },
        ],
    }
