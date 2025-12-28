from parser.models import (
    DType,
    Expression,
    Statement,
    CodeBlock,
    BinaryExpr,
    UnaryExpr,
    Identifier,
    IntLiteral,
    FloatLiteral,
    StringLiteral,
    BooleanLiteral,
    FunctionCall,
    PrintStm,
    VarDeclStm,
    AssignmentStm,
    ElifStm,
    IfStm,
    ElseStm,
    Program,
    Operation,
    WhileStm,
    FunStm,
    Arg,
    ReturnStm
)

from lexer import Lexer, TokenType, Token
from typing import List


# =========================
# Error Handling
# =========================
class ParserError(Exception):
    pass


# =========================
# Operator Mapping
# =========================
Operator = {
    TokenType.PLUS: Operation.ADD,
    TokenType.MINUS: Operation.MINUS,
    TokenType.MULTIPLY: Operation.MULTIPLY,
    TokenType.DIVIDE: Operation.DIVIDE,

    TokenType.AND: Operation.AND,
    TokenType.OR: Operation.OR,
    TokenType.NOT: Operation.NOT,
    TokenType.XOR: Operation.XOR,
    TokenType.XNOR: Operation.XNOR,

    TokenType.EQUALS: Operation.EQ,
    TokenType.NOT_EQUALS: Operation.NEQ,
    TokenType.GREATER_THAN: Operation.GT,
    TokenType.LESS_THAN: Operation.LT,
    TokenType.GREATER_EQU: Operation.GTEQ,
    TokenType.LESSTHAN_EQU: Operation.LTEQ,
}


# =========================
# DType Mapping
# =========================
DTYPE_MAP = {
    TokenType.BOOL_TYPE: DType.BOOL,
    TokenType.FLOAT_TYPE: DType.FLOAT,
    TokenType.STR_TYPE: DType.STR,
    TokenType.INT_TYPE: DType.INT,
}


# =========================
# Parser
# =========================
class AST:
    def __init__(self, lexer: Lexer):
        self.tokens = lexer.get_list_of_token()
        self.pos = 0
        self.current: Token = self.tokens[self.pos]

    # -------------------------
    # Helpers
    # -------------------------
    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current = self.tokens[self.pos]

    def eat(self, t: TokenType):
        if self.current.token_type == t:
            self.advance()
        else:
            raise ParserError(
                f"Expected {t.name}, got {self.current.token_type.name} ({self.current.val})"
            )

    def peek(self):
        if self.pos + 1 < len(self.tokens):
            return self.tokens[self.pos + 1]
        return None

    # =========================
    # Expressions (precedence)
    # =========================
    def parse_expression(self) -> Expression:
        return self.parse_logical()

    def parse_logical(self):
        node = self.parse_comparison()
        while self.current.token_type in (TokenType.AND, TokenType.OR, TokenType.XOR, TokenType.XNOR):
            op = Operator[self.current.token_type]
            self.advance()
            right = self.parse_comparison()
            node = BinaryExpr(node, op, right)
        return node

    def parse_comparison(self):
        node = self.parse_term()
        while self.current.token_type in (
            TokenType.EQUALS, TokenType.NOT_EQUALS,
            TokenType.GREATER_THAN, TokenType.LESS_THAN,
            TokenType.GREATER_EQU, TokenType.LESSTHAN_EQU
        ):
            op = Operator[self.current.token_type]
            self.advance()
            right = self.parse_term()
            node = BinaryExpr(node, op, right)
        return node

    def parse_term(self):
        node = self.parse_factor()
        while self.current.token_type in (TokenType.PLUS, TokenType.MINUS):
            op = Operator[self.current.token_type]
            self.advance()
            right = self.parse_factor()
            node = BinaryExpr(node, op, right)
        return node

    def parse_factor(self):
        node = self.parse_unary()
        while self.current.token_type in (TokenType.MULTIPLY, TokenType.DIVIDE):
            op = Operator[self.current.token_type]
            self.advance()
            right = self.parse_unary()
            node = BinaryExpr(node, op, right)
        return node

    def parse_unary(self):
        if self.current.token_type in (TokenType.MINUS, TokenType.NOT):
            op = Operator[self.current.token_type]
            self.advance()
            return UnaryExpr(op, self.parse_unary())
        return self.parse_primary()

    def parse_primary(self):
        tok = self.current

        if tok.token_type == TokenType.NUMBER:
            self.advance()
            return IntLiteral(int(tok.val))

        if tok.token_type == TokenType.FLOAT_NUMBER:
            self.advance()
            return FloatLiteral(float(tok.val))

        if tok.token_type == TokenType.STRING:
            self.advance()
            return StringLiteral(tok.val)

        if tok.token_type in (TokenType.TRUE, TokenType.FALSE):
            self.advance()
            return BooleanLiteral(tok.val == "true")

        if tok.token_type == TokenType.IDENTIFIER:
            name = tok.val
            self.advance()
            
            # Check for function call
            if self.current.token_type == TokenType.LPARA:
                self.advance()
                args = []
                
                if self.current.token_type != TokenType.RPARE:
                    args.append(self.parse_expression())
                    
                    while self.current.token_type == TokenType.COMMA:
                        self.advance()
                        args.append(self.parse_expression())
                
                self.eat(TokenType.RPARE)
                return FunctionCall(name, args)
            
            # Just an identifier
            return Identifier(name)

        if tok.token_type == TokenType.LPARA:
            self.advance()
            expr = self.parse_expression()
            self.eat(TokenType.RPARE)
            return expr

        raise ParserError(f"Invalid expression: {tok.val}")

    # =========================
    # Statements
    # =========================
    def parse_var_decl(self):
        dtype = DTYPE_MAP[self.current.token_type]
        self.advance()

        name = self.current.val
        self.eat(TokenType.IDENTIFIER)

        self.eat(TokenType.EQUAL)
        value = self.parse_expression()
        self.eat(TokenType.SEMICOLUMN)

        return VarDeclStm(name, dtype, value)

    def parse_assignment(self):
        """Parse identifier = expression;"""
        name = self.current.val
        self.eat(TokenType.IDENTIFIER)
        self.eat(TokenType.EQUAL)
        value = self.parse_expression()
        self.eat(TokenType.SEMICOLUMN)
        return AssignmentStm(name, value)

    def parse_print(self):
        self.eat(TokenType.PRINT)
        self.eat(TokenType.LPARA)
        expr = self.parse_expression()
        self.eat(TokenType.RPARE)
        self.eat(TokenType.SEMICOLUMN)
        return PrintStm(expr)

    def parse_code_block(self) -> CodeBlock:
        self.eat(TokenType.LBRACE)
        statements = []
        while self.current.token_type != TokenType.RBRACE:
            statements.append(self.parse_statement())
        self.eat(TokenType.RBRACE)
        return CodeBlock(statements)

    def parse_if(self):
        self.eat(TokenType.IF)
        self.eat(TokenType.LPARA)
        condition = self.parse_expression()
        self.eat(TokenType.RPARE)

        then_block = self.parse_code_block()

        elifs = []
        while self.current.token_type == TokenType.ELIF:
            self.advance()
            self.eat(TokenType.LPARA)
            cond = self.parse_expression()
            self.eat(TokenType.RPARE)
            block = self.parse_code_block()
            elifs.append(ElifStm(cond, block))

        else_block = None
        if self.current.token_type == TokenType.ELSE:
            self.advance()
            else_block = ElseStm(self.parse_code_block())

        return IfStm(condition, then_block, elifs, else_block)

    def parse_while(self) -> WhileStm:
        self.eat(TokenType.WHILE)
        self.eat(TokenType.LPARA)
        cond = self.parse_expression()
        self.eat(TokenType.RPARE)
        code_block = self.parse_code_block()
        return WhileStm(
            condition=cond,
            code_block=code_block
        )
    
    def parse_return(self) -> ReturnStm:
        self.eat(TokenType.RET)
        value = self.parse_expression()
        self.eat(TokenType.SEMICOLUMN)
        return ReturnStm(value)
    
    def parse_return_type(self) -> DType:
        if self.current.token_type not in DTYPE_MAP:
            raise ParserError("Function must declare return type")
        dtype = DTYPE_MAP[self.current.token_type]
        self.advance()
        return dtype
    
    def parse_args(self) -> List[Arg]:
        args: List[Arg] = []

        if self.current.token_type == TokenType.RPARE:
            return args

        while True:
            if self.current.token_type not in DTYPE_MAP:
                raise ParserError("Expected argument type")

            dtype = DTYPE_MAP[self.current.token_type]
            self.advance()

            if self.current.token_type != TokenType.IDENTIFIER:
                raise ParserError("Expected argument name")

            name = self.current.val
            self.eat(TokenType.IDENTIFIER)

            args.append(Arg(name=name, dtype=dtype))

            if self.current.token_type == TokenType.COMMA:
                self.advance()
                continue
            break

        return args

    def parse_function(self) -> FunStm:
        self.eat(TokenType.FUNC)

        if self.current.token_type != TokenType.IDENTIFIER:
            raise ParserError("Expected function name")

        name = self.current.val
        self.eat(TokenType.IDENTIFIER)

        self.eat(TokenType.LPARA)
        args = self.parse_args()
        self.eat(TokenType.RPARE)

        return_type = self.parse_return_type()
        code_block = self.parse_code_block()

        # Enforce at least one return
        has_return = any(isinstance(stm, ReturnStm) for stm in code_block.statements)

        if not has_return:
            raise ParserError(f"Function '{name}' must contain a return statement")

        return FunStm(
            name=name,
            args=args,
            return_type=return_type,
            code_block=code_block
        )
    
    def parse_statement(self):
        t = self.current.token_type

        if t in DTYPE_MAP:
            return self.parse_var_decl()

        if t == TokenType.PRINT:
            return self.parse_print()

        if t == TokenType.IF:
            return self.parse_if()
        
        if t == TokenType.WHILE:
            return self.parse_while()
        
        if t == TokenType.FUNC:
            return self.parse_function()
        
        if t == TokenType.RET:
            return self.parse_return()
        
        # Check for assignment: identifier followed by =
        if t == TokenType.IDENTIFIER and self.peek() and self.peek().token_type == TokenType.EQUAL:
            return self.parse_assignment()
        
        # Otherwise might be a standalone expression (like function call)
        if t == TokenType.IDENTIFIER:
            expr = self.parse_expression()
            self.eat(TokenType.SEMICOLUMN)
            # Wrap in a statement-level construct if needed
            # For now, we'll just accept function calls as expressions
            return expr  # You might want to create an ExpressionStm wrapper

        raise ParserError(f"Unexpected token {self.current.val}")

    # =========================
    # Program
    # =========================
    def parse(self) -> Program:
        statements = []
        while self.current.token_type != TokenType.EOF:
            statements.append(self.parse_statement())
        return Program(statements)