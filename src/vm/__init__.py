from parser.models import (
    Program,
    Statement,
    Expression,
    VarDeclStm,
    AssignmentStm,
    PrintStm,
    IfStm,
    WhileStm,
    FunStm,
    ReturnStm,
    CodeBlock,
    IntLiteral,
    FloatLiteral,
    StringLiteral,
    BooleanLiteral,
    Identifier,
    BinaryExpr,
    UnaryExpr,
    FunctionCall,
    DType,
    Operation
)
from typing import Any, Dict, Optional


class VMError(Exception):
    pass


class ReturnException(Exception):
    """Used to handle return statements in functions"""
    def __init__(self, value):
        self.value = value


class BreakException(Exception):
    """Used to handle break statements in loops"""
    pass


class VM:
    def __init__(self):
        self.global_scope = {}
        self.local_scopes = []  # Stack of local scopes for functions
        self.functions = {}  # Store function definitions
        
    def get_current_scope(self) -> Dict[str, Any]:
        """Get the current active scope (local if in function, else global)"""
        if self.local_scopes:
            return self.local_scopes[-1]
        return self.global_scope
    
    def push_scope(self):
        """Create a new local scope (for function calls)"""
        self.local_scopes.append({})
    
    def pop_scope(self):
        """Remove the current local scope"""
        if self.local_scopes:
            self.local_scopes.pop()
    
    def set_variable(self, name: str, value: Any):
        """Set a variable in the current scope"""
        scope = self.get_current_scope()
        scope[name] = value
    
    def get_variable(self, name: str) -> Any:
        """Get a variable from current scope or global scope"""
        # Check local scope first
        if self.local_scopes:
            if name in self.local_scopes[-1]:
                return self.local_scopes[-1][name]
        
        # Then check global scope
        if name in self.global_scope:
            return self.global_scope[name]
        
        raise VMError(f"Variable '{name}' is not defined")
    
    def run(self, program: Program):
        """Execute the entire program"""
        for statement in program.statements:
            self.execute_statement(statement)
    
    # =========================
    # Statement Execution
    # =========================
    
    def execute_statement(self, statement: Statement) -> Any:
        """Execute a single statement"""
        if isinstance(statement, VarDeclStm):
            return self.execute_var_decl(statement)
        
        elif isinstance(statement, AssignmentStm):
            return self.execute_assignment(statement)
        
        elif isinstance(statement, PrintStm):
            return self.execute_print(statement)
        
        elif isinstance(statement, IfStm):
            return self.execute_if(statement)
        
        elif isinstance(statement, WhileStm):
            return self.execute_while(statement)
        
        elif isinstance(statement, FunStm):
            return self.execute_function_def(statement)
        
        elif isinstance(statement, ReturnStm):
            return self.execute_return(statement)
        
        elif isinstance(statement, Expression):
            # Handle expression statements (like standalone function calls)
            return self.evaluate_expression(statement)
        
        else:
            raise VMError(f"Unknown statement type: {type(statement)}")
    
    def execute_var_decl(self, stmt: VarDeclStm):
        """Execute variable declaration"""
        value = self.evaluate_expression(stmt.value)
        
        # Type checking (basic)
        if stmt.dtype == DType.INT and not isinstance(value, int):
            if isinstance(value, float):
                value = int(value)
            else:
                raise VMError(f"Type mismatch: expected int, got {type(value)}")
        
        elif stmt.dtype == DType.FLOAT and not isinstance(value, (int, float)):
            raise VMError(f"Type mismatch: expected float, got {type(value)}")
        
        elif stmt.dtype == DType.STR and not isinstance(value, str):
            raise VMError(f"Type mismatch: expected str, got {type(value)}")
        
        elif stmt.dtype == DType.BOOL and not isinstance(value, bool):
            raise VMError(f"Type mismatch: expected bool, got {type(value)}")
        
        self.set_variable(stmt.name, value)
    
    def execute_assignment(self, stmt: AssignmentStm):
        """Execute variable assignment (reassignment)"""
        value = self.evaluate_expression(stmt.value)
        
        # Check if variable exists
        try:
            self.get_variable(stmt.name)
        except VMError:
            raise VMError(f"Cannot assign to undefined variable '{stmt.name}'")
        
        self.set_variable(stmt.name, value)
    
    def execute_print(self, stmt: PrintStm):
        """Execute print statement"""
        value = self.evaluate_expression(stmt.expression)
        print(value)
    
    def execute_if(self, stmt: IfStm):
        """Execute if statement with elif and else"""
        condition = self.evaluate_expression(stmt.condition)
        
        if condition:
            self.execute_code_block(stmt.accepted_code_block)
        else:
            # Check elif conditions
            executed = False
            for elif_stmt in stmt.elifs:
                elif_cond = self.evaluate_expression(elif_stmt.condition)
                if elif_cond:
                    self.execute_code_block(elif_stmt.accepted_code_block)
                    executed = True
                    break
            
            # Execute else block if no elif was executed
            if not executed and stmt.reject_code_block:
                self.execute_code_block(stmt.reject_code_block.accepted_code_block)
    
    def execute_while(self, stmt: WhileStm):
        """Execute while loop"""
        try:
            while self.evaluate_expression(stmt.condition):
                try:
                    self.execute_code_block(stmt.code_block)
                except BreakException:
                    break
        except KeyboardInterrupt:
            print("\n[Loop interrupted by user]")
    
    def execute_function_def(self, stmt: FunStm):
        """Store function definition"""
        self.functions[stmt.name] = stmt
    
    def execute_return(self, stmt: ReturnStm):
        """Execute return statement"""
        value = self.evaluate_expression(stmt.value)
        raise ReturnException(value)
    
    def execute_code_block(self, block: CodeBlock):
        """Execute a block of statements"""
        for statement in block.statements:
            self.execute_statement(statement)
    
    # =========================
    # Expression Evaluation
    # =========================
    
    def evaluate_expression(self, expr: Expression) -> Any:
        """Evaluate an expression and return its value"""
        if isinstance(expr, IntLiteral):
            return expr.value
        
        elif isinstance(expr, FloatLiteral):
            return expr.value
        
        elif isinstance(expr, StringLiteral):
            return expr.value
        
        elif isinstance(expr, BooleanLiteral):
            return expr.value
        
        elif isinstance(expr, Identifier):
            return self.get_variable(expr.name)
        
        elif isinstance(expr, BinaryExpr):
            return self.evaluate_binary(expr)
        
        elif isinstance(expr, UnaryExpr):
            return self.evaluate_unary(expr)
        
        elif isinstance(expr, FunctionCall):
            return self.evaluate_function_call(expr)
        
        else:
            raise VMError(f"Unknown expression type: {type(expr)}")
    
    def evaluate_binary(self, expr: BinaryExpr) -> Any:
        """Evaluate binary expression"""
        left = self.evaluate_expression(expr.left)
        right = self.evaluate_expression(expr.right)
        
        op = expr.op
        
        # Arithmetic operations
        if op == Operation.ADD:
            return left + right
        elif op == Operation.MINUS:
            return left - right
        elif op == Operation.MULTIPLY:
            return left * right
        elif op == Operation.DIVIDE:
            if right == 0:
                raise VMError("Division by zero")
            return left / right
        
        # Comparison operations
        elif op == Operation.EQ:
            return left == right
        elif op == Operation.NEQ:
            return left != right
        elif op == Operation.GT:
            return left > right
        elif op == Operation.LT:
            return left < right
        elif op == Operation.GTEQ:
            return left >= right
        elif op == Operation.LTEQ:
            return left <= right
        
        # Logical operations
        elif op == Operation.AND:
            return bool(left) and bool(right)
        elif op == Operation.OR:
            return bool(left) or bool(right)
        elif op == Operation.XOR:
            return bool(left) ^ bool(right)
        elif op == Operation.XNOR:
            return not (bool(left) ^ bool(right))
        
        else:
            raise VMError(f"Unknown binary operation: {op}")
    
    def evaluate_unary(self, expr: UnaryExpr) -> Any:
        """Evaluate unary expression"""
        operand = self.evaluate_expression(expr.operand)
        
        if expr.op == Operation.MINUS:
            return -operand
        elif expr.op == Operation.NOT:
            return not bool(operand)
        else:
            raise VMError(f"Unknown unary operation: {expr.op}")
    
    def evaluate_function_call(self, expr: FunctionCall) -> Any:
        """Evaluate function call"""
        if expr.name not in self.functions:
            raise VMError(f"Function '{expr.name}' is not defined")
        
        func = self.functions[expr.name]
        
        # Check argument count
        if len(expr.arguments) != len(func.args):
            raise VMError(
                f"Function '{expr.name}' expects {len(func.args)} arguments, "
                f"got {len(expr.arguments)}"
            )
        
        # Create new scope for function
        self.push_scope()
        
        # Bind arguments
        for arg_def, arg_expr in zip(func.args, expr.arguments):
            arg_value = self.evaluate_expression(arg_expr)
            self.set_variable(arg_def.name, arg_value)
        
        # Execute function body
        try:
            self.execute_code_block(func.code_block)
            # If no return statement was executed
            raise VMError(f"Function '{expr.name}' did not return a value")
        except ReturnException as e:
            return_value = e.value
        finally:
            self.pop_scope()
        
        return return_value


# =========================
# Usage Example
# =========================
def run_program(program: Program):
    """Convenience function to run a program"""
    vm = VM()
    try:
        vm.run(program)
    except VMError as e:
        print(f"Runtime Error: {e}")
    except KeyboardInterrupt:
        print("\n[Program interrupted]")


# Example usage:
# from lexer import Lexer
# from parser import AST
# 
# code = """
# int x = 5;
# int y = 10;
# print(x + y);
# """
# 
# lexer = Lexer(code)
# parser = AST(lexer)
# program = parser.parse()
# run_program(program)