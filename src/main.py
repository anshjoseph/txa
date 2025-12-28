from lexer import Lexer
from parser import AST
from vm import VM, run_program
import sys
import json


if len(sys.argv) == 2:
    src = None
    with open(sys.argv[-1], 'r') as file:
        src = file.read()
    lexer = Lexer(src)
    
    ast = AST(lexer)
    program = ast.parse()
    run_program(program)
else:
    print(sys.argv)
    print("File is not passed")
