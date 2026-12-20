import subprocess
import sys
from pathlib import Path 

def compile_and_run(tmp_path, program):
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe" 
    process = subprocess.run([output], capture_output = True, text=True)

    assert process.returncode == 0
    return process.stdout

def test_compiled_program_prints_value(tmp_path):
    program = "print(42);"
    assert compile_and_run(tmp_path, program) == "42\n"

def test_compiled_program_prints_multiple_statements_in_order(tmp_path):
    program = "print(1); print(2);"
    assert compile_and_run(tmp_path, program) == "1\n2\n"

def test_invalid_source_file_is_rejected(tmp_path):
    program = "print(42)"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path, capture_output = True, text=True)

    assert process.returncode != 0
    assert process.stdout == "Error: Expected SEMICOLON\n"

def test_compiled_program_adds_correctly(tmp_path):
    program = "print(1+2);"
    assert compile_and_run(tmp_path, program) == "3\n"

def test_compiled_program_multiple_adds_correctly(tmp_path):
    program = "print(1 + 2 + 3);"
    assert compile_and_run(tmp_path, program) == "6\n"


def test_compiled_program_multiple_subtracts_correctly(tmp_path):
    program = "print(10 - 3 - 2);"
    assert compile_and_run(tmp_path, program) == "5\n"

def test_compiled_program_add_subtract_correctly(tmp_path):
    program = "print(10 - 3 + 2);"
    assert compile_and_run(tmp_path, program) == "9\n"

def test_compiled_program_multiply_right_precedence(tmp_path):
    program = "print(2 + 3 * 4);"
    assert compile_and_run(tmp_path, program) == "14\n"


def test_compiled_program_multiply_left_precedence(tmp_path):
    program = "print(2 * 3 + 4);"
    assert compile_and_run(tmp_path, program) == "10\n"

def test_compiled_program_float_outputs_correctly(tmp_path):
    program = "print(1.23);"
    assert compile_and_run(tmp_path, program) == "1.23\n"

def test_compiled_program_add_int_float_outputs_correctly(tmp_path):
    program = "print(1 + 2.3);"
    assert compile_and_run(tmp_path, program) == "3.3\n"

def test_compiled_program_nested_int_float_outputs_correctly(tmp_path):
    program = "print((1 + 2) * 3.4);"
    assert compile_and_run(tmp_path, program) == "10.2\n"

def test_compiled_program_long_float_outputs_correctly(tmp_path):
    program = "print(1.23456789);"
    assert compile_and_run(tmp_path, program) == "1.23456789\n"

def test_compiled_program_division_outputs_correctly(tmp_path):
    program = "print(3/2);"
    assert compile_and_run(tmp_path, program) == "1.5\n"

def test_compiled_program_multiplication_division_outputs_correctly(tmp_path):
    program = "print(12 / 3 * 2);"
    assert compile_and_run(tmp_path, program) == "8\n"

def test_compiled_program_division_by_zero_errors_correctly(tmp_path):
    program = "print(3/0);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe" 
    process = subprocess.run([output], capture_output = True, text=True)

    assert process.returncode == 1
    assert process.stderr == "Error: division by zero\n"

def test_compiled_program_division_by_zero_expression_errors_correctly(tmp_path):
    program = "print(3/(1-1));"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe" 
    process = subprocess.run([output], capture_output = True, text=True)

    assert process.returncode == 1
    assert process.stderr == "Error: division by zero\n"

def test_compiled_program_negated_outputs_correctly(tmp_path):
    program = "print(-2 + 3);"
    assert compile_and_run(tmp_path, program) == "1\n"


def test_compiled_program_negated_expression_outputs_correctly(tmp_path):
    program = "print(-(2 + 3));"
    assert compile_and_run(tmp_path, program) == "-5\n"

def test_compiled_empty_program_does_nothing(tmp_path):
    program = ""
    assert compile_and_run(tmp_path, program) == ""

def test_compiled_program_int_float_outputs_correctly(tmp_path):
    program = "print(1); print(2.5);"
    assert compile_and_run(tmp_path, program) == "1\n2.5\n"
