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
        value = self.parse_unary()
        next_token = self.peek() 

        while next_token and next_token["kind"] in ["STAR", "SLASH"]:
            if next_token["kind"] == "STAR":
                self.consume("STAR")
                right = self.parse_unary()
                value = {"kind": "MULTIPLY", "left": value, "right": right}
            elif next_token["kind"] == "SLASH":
                self.consume("SLASH")
                right = self.parse_unary()
                value = {"kind": "DIVIDE", "left": value, "right": right}
            next_token = self.peek()
        
        return value 
    
    def parse_expression(self):
        value = self.parse_multiplication()
        next_token = self.peek()
        while next_token and next_token["kind"] in ["PLUS", "MINUS"]:
            if next_token["kind"] == "PLUS":
                self.consume("PLUS")
                right = self.parse_multiplication()
                value = {"kind": "ADD", "left": value, "right": right}
            elif next_token["kind"] == "MINUS":
                self.consume("MINUS")
                right = self.parse_multiplication()
                value = {"kind": "SUBTRACT", "left": value, "right": right}
            next_token = self.peek()
        
        return value
    
    def parse_primary(self):
        next_token = self.peek() 
        if next_token and next_token["kind"] == "LEFT_PAREN":
            self.consume("LEFT_PAREN")
            tree = self.parse_expression()
            self.consume("RIGHT_PAREN")
            return tree
        elif next_token and next_token["kind"] == "FLOAT":
            return self.consume("FLOAT")
        else:
            return self.consume("INTEGER") 
    
    def parse_unary(self):
        next_token = self.peek() 
        if next_token and next_token["kind"] == "MINUS":
            self.consume("MINUS")
            return {"kind": "NEGATE", "operand": self.parse_unary()}
        return self.parse_primary() 

    def parse_statement(self):
        self.consume("PRINT")
        self.consume("LEFT_PAREN")

        value = self.parse_expression()

        self.consume("RIGHT_PAREN")
        self.consume("SEMICOLON")
    
        return {"kind": "PRINT_STATEMENT", "value": value}


def parse(tokens):
    parser = Parser(tokens)
    statements = []

    while parser.peek():
        statements.append(parser.parse_statement())
    
    return {"kind": "PROGRAM", "statements": statements}
