from enum import Enum

class TokenType(str, Enum):

    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    FLOAT_NUMBER = "FLOAT_NUMBER"
    STRING = "STRING"
    
    STR_TYPE = "STR_TYPE"
    INT_TYPE = "INT_TYPE"
    FLOAT_TYPE = "FLOAT_TYPE"
    BOOL_TYPE = "BOOL_TYPE"

    TRUE = "TRUE"
    FALSE = "FALSE"

    IF = "IF"
    ELIF = "ELIF"
    ELSE = "ELSE"

    FUNC = "FUNC"
    RET = "RET"

    WHILE = "WHILE"
    BREAK = "BREAK"

    PRINT = "PRINT"

    EQUAL = "EQUAL"
    PLUS = "PLUS"
    MINUS = "MINUS"
    DIVIDE = "DIVIDE"
    MULTIPLY = "MULTIPLY"
    LPARA = "LPARA"
    RPARE = "RPARA"
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    SEMICOLUMN = "SEMICOLUMN"
    COMMA  = "COMMA"
    
    GREATER_EQU   = "GREATER_EQU"    # >=
    LESSTHAN_EQU  = "LESSTHAN_EQU"   # <=
    GREATER_THAN  = "GREATER_THAN"  # >
    LESS_THAN     = "LESS_THAN"     # <
    EQUALS        = "EQUALS"         # ==
    NOT_EQUALS    = "NOT_EQUALS"     # !=

    OR = "OR"
    AND = "AND"
    NOT = "NOT"
    XOR = "XOR"
    XNOR = "XNOR"

    EOF = "EOF"


KEYWORD = {
    "if" : TokenType.IF,
    "else" : TokenType.ELSE,
    "elif" : TokenType.ELIF,
    "true" : TokenType.TRUE,
    "false" : TokenType.FALSE,
    "int" : TokenType.INT_TYPE,
    "float" : TokenType.FLOAT_TYPE,
    "str" : TokenType.STR_TYPE,
    "bool" : TokenType.BOOL_TYPE,

    "eq":    TokenType.EQUALS,     # ==
    "neq":   TokenType.NOT_EQUALS,     # !=
    "gt":    TokenType.GREATER_THAN,   # >
    "lt":    TokenType.LESS_THAN,      # <
    "gteq":  TokenType.GREATER_EQU,    # >=
    "lteq":  TokenType.LESSTHAN_EQU,   # <=


    "or" : TokenType.OR,
    "and" : TokenType.AND,
    "not" : TokenType.NOT,
    "xor" : TokenType.XOR,  # FIXED: was mapping to XNOR
    "xnor" : TokenType.XNOR,

    "print" : TokenType.PRINT,

    "func" : TokenType.FUNC,
    "ret" : TokenType.RET,

    "while" : TokenType.WHILE,
    "break" : TokenType.BREAK
}

SYMBOL = {
    "/" : TokenType.DIVIDE,
    "*" : TokenType.MULTIPLY,
    "-" : TokenType.MINUS,
    "+" : TokenType.PLUS,
    ";" : TokenType.SEMICOLUMN,
    "(" : TokenType.LPARA,
    ")" : TokenType.RPARE,
    "{" : TokenType.LBRACE,
    "}" : TokenType.RBRACE,
    "=" : TokenType.EQUAL,
    "," : TokenType.COMMA
}