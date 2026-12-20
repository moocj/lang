import sys 
import subprocess
from lexer import tokenize
from parser import parse
from type_checker import expression_type 

file = sys.argv[1]

def generate_expression(node):
    if node["kind"] == "INTEGER":
        value = int(node["text"])
        if value > 32767:
            raise ValueError("Value exceeded 32767")
    elif node["kind"] == "FLOAT":
        value = node["text"]
    elif node["kind"] == "ADD":
        left = generate_expression(node["left"])
        right = generate_expression(node["right"])
        value = f"({left} + {right})"
    elif node["kind"] == "SUBTRACT":
        left = generate_expression(node["left"])
        right = generate_expression(node["right"])
        value = f"({left} - {right})"
    elif node["kind"] == "MULTIPLY":
        left = generate_expression(node["left"])
        right = generate_expression(node["right"])
        value = f"({left} * {right})"
    elif node["kind"] == "DIVIDE":
        left = generate_expression(node["left"])
        right = generate_expression(node["right"])
        value = f"(divide({left}, {right}))"
    elif node["kind"] == "NEGATE":
        operand = generate_expression(node["operand"])
        value = f"((-{operand}))"
    else:
        raise ValueError(f"{node} is not recognised")
    return str(value)

with open(file, encoding='utf-8') as f:
    source_code = f.read() 

try:
    tokens = tokenize(source_code)
    parsed = parse(tokens)
    value = generate_expression(parsed["value"])
    value_type = expression_type(parsed["value"])
except ValueError as e:
    print(f"Error: {e}")
    sys.exit(1)

format_type = "d" if value_type == "INTEGER" else ".15g"

c_statement = fr"""#include <stdio.h> 
#include <stdlib.h> 

double divide(double numerator, double denominator) {{
    if (denominator == 0) {{
        fprintf(stderr, "Error: division by zero\n");
        exit(1);
    }}
    return numerator / denominator;
}}

int main(void) {{
    printf("%{format_type}\n", {value});
    return 0;
}}"""

with open("output.c", "w", encoding='utf-8') as f:
    f.write(c_statement)

process = subprocess.run(["gcc", "output.c", "-o", "output.exe"])

if process.returncode != 0:
    print("Error: GCC compilation failed")
    sys.exit(1)
else:
    print("The program compiled successfully.")


