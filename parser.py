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
    
    def parse_multiplication(self):
        value = self.consume("INTEGER")
        next_token = self.peek() 

        while next_token and next_token["kind"] == "STAR":
            self.consume("STAR")
            right = self.consume("INTEGER")
            value = {"kind": "MULTIPLY", "left": value, "right": right}
            next_token = self.peek() 
        
        return value 

def parse(tokens):
    parser = Parser(tokens)

    parser.consume("PRINT")
    parser.consume("LEFT_PAREN")

    value = parser.parse_multiplication()
    next_token = parser.peek()
    while next_token and next_token["kind"] in ["PLUS", "MINUS"]:
        if next_token["kind"] == "PLUS":
            parser.consume("PLUS")
            right = parser.parse_multiplication()
            value = {"kind": "ADD", "left": value, "right": right}
        elif next_token["kind"] == "MINUS":
            parser.consume("MINUS")
            right = parser.parse_multiplication()
            value = {"kind": "SUBTRACT", "left": value, "right": right}
        next_token = parser.peek()

    parser.consume("RIGHT_PAREN")
    parser.consume("SEMICOLON")

    if len(parser.tokens) != parser.position:
        raise ValueError("Unexpected extra tokens at the end.")
    
    return {"kind": "PRINT_STATEMENT", "value": value}
