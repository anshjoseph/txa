from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


# =========================
# Data Types
# =========================

class DType(Enum):
    INT   = "int"
    STR   = "str"
    FLOAT = "float"
    BOOL  = "bool"

class Operation(Enum):
    ADD = "add"
    DIVIDE = "divide"
    MULTIPLY = "multiply"
    MINUS = "minus"
    
    OR = "or"
    AND = "and"
    NOT = "not"
    XOR = "xor"
    XNOR = "xnor"

    EQ = "eq"
    NEQ = "neq"
    GT = "gt"
    LT = "lt"
    GTEQ = "gteq"
    LTEQ = "lteq"



# =========================
# Base AST Nodes
# =========================

@dataclass
class Expression:
    pass

@dataclass
class UnaryExpr(Expression):
    op: str
    operand: Expression   # <-- the field is called `operand`

@dataclass
class Statement:
    pass


# =========================
# Expressions
# =========================

@dataclass
class BinaryExpr(Expression):
    left: Expression
    op: str
    right: Expression


@dataclass
class UnaryExpr(Expression):
    op: str
    operand: Expression


@dataclass
class Identifier(Expression):
    name: str


@dataclass
class IntLiteral(Expression):
    value: int


@dataclass
class FloatLiteral(Expression):
    value: float


@dataclass
class StringLiteral(Expression):
    value: str


@dataclass
class BooleanLiteral(Expression):
    value: bool


# =========================
# Statements
# =========================

@dataclass
class PrintStm(Statement):
    expression: Expression


@dataclass
class ReturnStm(Statement):
    value: Optional[Expression] = None


@dataclass
class VarDeclStm(Statement):
    name: str
    dtype: DType
    value: Optional[Expression] = None


# =========================
# Code Block
# =========================

@dataclass
class CodeBlock:
    statements: List[Statement] = field(default_factory=list)


# =========================
# Control Flow
# =========================

@dataclass
class ElifStm(Statement):
    condition: Expression
    accepted_code_block: CodeBlock

@dataclass
class ElseStm(Statement):
    accepted_code_block: CodeBlock

@dataclass
class IfStm(Statement):
    condition: Expression
    accepted_code_block: CodeBlock
    elifs: List[ElifStm] = field(default_factory=list)
    reject_code_block: Optional[ElifStm] = None


# =========================
# Loop Flow
# =========================

@dataclass
class WhileStm(Statement):
    condition: Expression
    code_block: CodeBlock


# =========================
# Function Flow
# =========================

@dataclass
class Arg:
    name: str
    dtype: DType


@dataclass
class FunStm(Statement):
    name: str
    args: List[Arg] = field(default_factory=list)
    return_type: Optional[DType] = None
    code_block: CodeBlock = field(default_factory=CodeBlock)



@dataclass
class FunctionCall(Expression):
    name: str
    arguments: List[Expression] = field(default_factory=list)

@dataclass
class AssignmentStm(Statement):
    name: str
    value: Expression

# =========================
# Program Root
# =========================

@dataclass
class Program:
    statements: List[Statement] = field(default_factory=list)



    