import subprocess
import sys
from pathlib import Path 

def test_compiled_program_prints_value(tmp_path):
    program = "print(42);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe" 
    process = subprocess.run([output], capture_output = True, text=True)

    assert process.returncode == 0
    assert process.stdout == "42\n"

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
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "3\n"

def test_compiled_program_multiple_adds_correctly(tmp_path):
    program = "print(1 + 2 + 3);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "6\n"


def test_compiled_program_multiple_subtracts_correctly(tmp_path):
    program = "print(10 - 3 - 2);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "5\n"

def test_compiled_program_add_subtract_correctly(tmp_path):
    program = "print(10 - 3 + 2);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "9\n"

def test_compiled_program_multiply_right_precedence(tmp_path):
    program = "print(2 + 3 * 4);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "14\n"


def test_compiled_program_multiply_left_precedence(tmp_path):
    program = "print(2 * 3 + 4);"
    source_file = tmp_path / "test.lang"
    source_file.write_text(program, encoding="utf-8")
    compiler_path = Path("compiler.py")
    process = subprocess.run([sys.executable, compiler_path.resolve(), source_file], cwd=tmp_path)

    assert process.returncode == 0

    output = tmp_path / "output.exe"
    process = subprocess.run([output], capture_output=True, text=True)

    assert process.returncode == 0
    assert process.stdout == "10\n"
