# nammalang/interpreter.py

from nammalang.ast import (
    Program, Literal, Identifier, BinaryExpression, VariableDeclaration, 
    PrintStatement, BlockStatement, IfStatement, WhileStatement, AssignmentStatement,
    FunctionDeclaration, ReturnStatement, FunctionCall, ASTNode
)
from nammalang.environment import Environment
from nammalang.shared import TokenType

# Exception to bubble up return values from nested blocks
class ReturnException(Exception):
    def __init__(self, value):
        self.value = value

def interpret(node, environment):
    """Recursively evaluates the AST node."""

    if isinstance(node, Program):
        return evaluate_block(node.body, environment)

    if isinstance(node, VariableDeclaration):
        value = interpret(node.value, environment)
        environment.declare_var(node.name, value)
        return None # <-- FIX: Return None to ensure block execution continues

    if isinstance(node, AssignmentStatement):
        value = interpret(node.value, environment)
        environment.assign_var(node.name, value)
        return None # <-- FIX: Return None to ensure block execution continues
    
    if isinstance(node, PrintStatement):
        value = interpret(node.expression, environment)
        # Convert Python True/False back to Nammalang sari/tappu
        if isinstance(value, bool):
            print("sari" if value else "tappu")
        elif value is None:
            print("nalla")
        else:
            print(value)
        return None # <-- PrintStatement should return None
    
    if isinstance(node, Identifier):
        return environment.lookup_var(node.name)

    if isinstance(node, Literal):
        return node.value

    if isinstance(node, BinaryExpression):
        return evaluate_binary_expression(node, environment)
    
    if isinstance(node, FunctionDeclaration):
        return environment.declare_var(node.name, node)

    if isinstance(node, FunctionCall):
        return evaluate_function_call(node, environment)
    
    if isinstance(node, ReturnStatement):
        value = interpret(node.expression, environment) if node.expression else None
        raise ReturnException(value)

    if isinstance(node, IfStatement):
        return evaluate_if_statement(node, environment)

    if isinstance(node, WhileStatement):
        return evaluate_while_statement(node, environment)
    
    if isinstance(node, BlockStatement):
        return evaluate_block(node.statements, environment)

    # If the node is an expression (e.g., arithmetic) that isn't wrapped in a statement, evaluate it and discard the result
    if not isinstance(node, (VariableDeclaration, AssignmentStatement, PrintStatement, FunctionDeclaration, IfStatement, WhileStatement, ReturnStatement, BlockStatement, Program)):
        interpret(node, environment)
        return None 
    
    raise Exception(f"RUNTIME ERROR: Unknown AST Node type for interpretation: {node.__class__.__name__}")

def evaluate_block(statements, environment):
    """Executes a list of statements."""
    for statement in statements:
        interpret(statement, environment)
    return None # Ensure block always returns None if no explicit return is hit

def evaluate_binary_expression(node, environment):
    left = interpret(node.left, environment)
    right = interpret(node.right, environment)
    op = node.operator

    # Arithmetic
    if op == '+':
        if isinstance(left, str) or isinstance(right, str): return str(left) + str(right)
        return left + right
    if op == '-': return left - right
    if op == '*': return left * right
    if op == '/':
        if right == 0: raise Exception("RUNTIME ERROR: Division by zero")
        return left / right

    # Comparison
    if op == '==': return left == right
    if op == '<': return left < right
    if op == '>': return left > right

    raise Exception(f"RUNTIME ERROR: Cannot apply operator '{op}' to values {left} and {right}.")

def evaluate_if_statement(node, environment):
    condition_value = interpret(node.condition, environment)
    if not isinstance(condition_value, bool):
        raise Exception("RUNTIME ERROR: Conditional expression must evaluate to boolean.")

    if condition_value:
        return evaluate_block(node.then_branch.statements, environment)
    
    for cond, branch in node.else_if_branches:
        elif_condition = interpret(cond, environment)
        if elif_condition:
            return evaluate_block(branch.statements, environment)

    if node.else_branch:
        return evaluate_block(node.else_branch.statements, environment)
    
    return None

def evaluate_while_statement(node, environment):
    local_env = Environment(environment)
    while True:
        condition_value = interpret(node.condition, local_env)
        if not condition_value:
            break
        
        evaluate_block(node.body.statements, local_env)
    return None

def evaluate_function_call(node, environment):
    func_definition = environment.lookup_var(node.name)
    
    if not isinstance(func_definition, FunctionDeclaration):
        raise Exception(f"RUNTIME ERROR: Identifier '{node.name}' is not a function.")

    call_env = Environment(environment) 
    
    if len(node.arguments) != len(func_definition.parameters):
        raise Exception(f"RUNTIME ERROR: Function '{node.name}' expected {len(func_definition.parameters)} arguments but received {len(node.arguments)}.")

    # 1. Bind Arguments to Parameters
    for arg_expr, param_token in zip(node.arguments, func_definition.parameters):
        arg_value = interpret(arg_expr, environment) # Arguments evaluated in the caller's scope
        call_env.declare_var(param_token.value, arg_value)

    # 2. Execute Function Body
    try:
        evaluate_block(func_definition.body.statements, call_env)
    except ReturnException as e:
        return e.value
    
    return None