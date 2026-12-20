from lexer import read_integer, tokenize
import pytest 

def test_read_integer():
    digits, position = read_integer("42);", 0)

    assert digits == "42"
    assert position == 2

    digits, position = read_integer("123", 0)
    
    assert digits == "123"
    assert position == 3

    digits, position = read_integer("x7;", 1)

    assert digits == "7"
    assert position == 2

def test_numbers_with_whitespace_are_tokenized():
    tokens = tokenize("12 54 32")
    assert tokens == [{'kind': 'INTEGER', 'text': '12'}, {'kind': 'INTEGER', 'text': '54'}, {'kind': 'INTEGER', 'text': '32'}]

def test_numbers_with_parens_and_semicolons_are_tokenized():
    tokens = tokenize("12 54 (32);")
    assert tokens == [{'kind': 'INTEGER', 'text': '12'}, {'kind': 'INTEGER', 'text': '54'}, {'kind': 'LEFT_PAREN', 'text': '('}, {'kind': 'INTEGER', 'text': '32'}, {'kind': 'RIGHT_PAREN', 'text': ')'}, {'kind': 'SEMICOLON', 'text': ';'}]


def test_unexpected_character_in_tokenizer_raises():
    with pytest.raises(ValueError):
        tokenize("12 54 32 @")

def test_tokenizer_matches_print():
    tokens = tokenize("print")
    assert tokens == [{'kind': 'PRINT', 'text': 'print'}]

def test_tokenizer_matches_printer():
    tokens = tokenize("printer")
    assert tokens == [{'kind': 'IDENTIFIER', 'text': 'printer'}]

def test_tokenizer_on_upper_case_raises():
    with pytest.raises(ValueError):
        tokenize("printABC")

def test_tokenizer_on_non_ascii_letters_raises():
    with pytest.raises(ValueError):
        tokenize("é")

def test_tokenizer_recognises_plus():
    tokens = tokenize("2+3")
    assert tokens == [{'kind': 'INTEGER', 'text': '2'}, {'kind': 'PLUS', 'text': '+'}, {'kind': 'INTEGER', 'text': '3'}]

def test_tokenizer_recognises_minus():
    tokens = tokenize("3-2")
    assert tokens == [{'kind': 'INTEGER', 'text': '3'}, {'kind': 'MINUS', 'text': '-'}, {'kind': 'INTEGER', 'text': '2'}]
    
def test_tokenizer_recognises_star():
    tokens = tokenize("3*2")
    assert tokens == [{'kind': 'INTEGER', 'text': '3'}, {'kind': 'STAR', 'text': '*'}, {'kind': 'INTEGER', 'text': '2'}]

def test_read_float():
    tokens = tokenize("12.5")
    assert tokens == [{"kind": "FLOAT", "text": "12.5"}]

def test_read_invalid_float_raises():
    with pytest.raises(ValueError):
        tokenize("12.")

def test_read_slash():
    tokens = tokenize("3/2")
    assert tokens == [{'kind': 'INTEGER', 'text': '3'}, {'kind': 'SLASH', 'text': '/'}, {'kind': 'INTEGER', 'text': '2'}]