class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
    
    def consume(self, kind):
        """kind represents the expected token kind"""
        if len(self.tokens) == self.position or self.tokens[self.position]["kind"] != kind:
            raise ValueError(f"Expected {kind}")
        token = self.tokens[self.position]
        self.position += 1
        return token

    def peek(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

def parse(tokens):
    parser = Parser(tokens)

    parser.consume("PRINT")
    parser.consume("LEFT_PAREN")

    integer_token = parser.consume("INTEGER")
    value = integer_token
    next_token = parser.peek()
    while next_token and next_token["kind"] == "PLUS":
        parser.consume("PLUS")
        next_integer_token = parser.consume("INTEGER")
        value = {"kind": "ADD", "left": value, "right": next_integer_token}
        next_token = parser.peek()
    parser.consume("RIGHT_PAREN")
    parser.consume("SEMICOLON")

    if len(parser.tokens) != parser.position:
        raise ValueError("Unexpected extra tokens at the end.")
    
    return {"kind": "PRINT_STATEMENT", "value": value}
