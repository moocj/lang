from type_checker import expression_type
from lexer import tokenize
from parser import parse
import pytest


def test_expression_type_returns_integer():
    result = expression_type(tokenize("12")[0])
    assert result == "INTEGER"

def test_expression_type_returns_float():
    result = expression_type(tokenize("12.5")[0])
    assert result == "FLOAT"

def test_invalid_expression_type_raises():
    with pytest.raises(ValueError):
        expression_type(tokenize("abc")[0])

def test_expression_type_add_int_float():
    result = expression_type(parse(tokenize("print(1 + 2.0);"))["statements"][0]["value"])
    assert result == "FLOAT"

def test_expression_type_add_float_int():
    result = expression_type(parse(tokenize("print(1.0 + 2);"))["statements"][0]["value"])
    assert result == "FLOAT"

def test_expression_type_add_int_int():
    result = expression_type(parse(tokenize("print(1 + 2);"))["statements"][0]["value"])
    assert result == "INTEGER"

def test_expression_type_subtract_int_float():
    result = expression_type(parse(tokenize("print(2 - 1.0);"))["statements"][0]["value"])
    assert result == "FLOAT"

def test_expression_type_multiply_int_float():
    result = expression_type(parse(tokenize("print(1 * 2.0);"))["statements"][0]["value"])
    assert result == "FLOAT"

def test_expression_type_divide_int():
    result = expression_type(parse(tokenize("print(3/2);"))["statements"][0]["value"])
    assert result == "FLOAT"

def test_expression_type_negated_float():
    result = expression_type(parse(tokenize("print(-1.5);"))["statements"][0]["value"])
    assert result == "FLOAT"
