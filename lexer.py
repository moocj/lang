LOWERCASE_LETTERS = "abcdefghijklmnopqrstuvwxyz"

def read_integer(source, position):
    digits = ""
    while position < len(source) and source[position] in "0123456789":
        digits += source[position]
        position += 1
    
    return (digits, position)

def read_word(source, position):
    word = ""
    while position < len(source) and source[position] in LOWERCASE_LETTERS:
        word += source[position]
        position += 1
    
    return (word, position)

def read_number(source, position):
    digits, position = read_integer(source, position)

    if position < len(source) and source[position] == ".":
        position += 1
        decimal, position = read_integer(source, position)

        if not decimal:
            raise ValueError("Missing a digit after the decimal point.")
        
        return ({"kind": "FLOAT", "text": f"{digits}.{decimal}"}, position)

    return ({"kind": "INTEGER", "text": digits}, position)

def tokenize(source):
    position = 0
    tokens = []
    
    while position < len(source):
        char = source[position]
        if char in "0123456789":
            token, position = read_number(source, position)
            tokens.append(token)
        elif char.isspace():
            position += 1
        elif char in "();":
            if char == "(":
                kind = "LEFT_PAREN"
            elif char == ")":
                kind = "RIGHT_PAREN"
            else:
                kind = "SEMICOLON"
            tokens.append({"kind": kind, "text": char})
            position += 1
        elif char in LOWERCASE_LETTERS:
            word, position = read_word(source, position)
            if word == "print":
                kind = "PRINT"
            else:
                kind = "IDENTIFIER"
            tokens.append({"kind": kind, "text": word})
        elif char == "+":
            tokens.append({"kind": "PLUS", "text": char})
            position += 1
        elif char == "-":
            tokens.append({"kind": "MINUS", "text": char})
            position += 1
        elif char == "*":
            tokens.append({"kind": "STAR", "text": char})
            position += 1
        elif char == "/":
            tokens.append({"kind": "SLASH", "text": char})
            position += 1
        else:
            raise ValueError(f"Unexpected character {char}")

    return tokens
