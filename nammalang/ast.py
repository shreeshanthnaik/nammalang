# nammalang/ast.py

# Base Class
class ASTNode:
    """Base class for all AST nodes."""
    pass

# --- Expression Nodes ---

class Literal(ASTNode):
    """Represents numbers, strings, and booleans."""
    def __init__(self, token):
        self.token = token
        self.value = token.value

class Identifier(ASTNode):
    """Represents variable names."""
    def __init__(self, token):
        self.token = token
        self.name = token.value

class BinaryExpression(ASTNode):
    """Represents binary operations (e.g., a + b)."""
    def __init__(self, left, operator_token, right):
        self.left = left
        self.operator = operator_token.value
        self.right = right
        self.operator_token = operator_token

class FunctionCall(ASTNode):
    """Represents a function call."""
    def __init__(self, name_token, arguments):
        self.name = name_token.value
        self.arguments = arguments
        self.token = name_token

# --- Statement Nodes ---

class Program(ASTNode):
    """Represents the entire Nammalang program."""
    def __init__(self, body):
        self.body = body # List of statements

class VariableDeclaration(ASTNode):
    """Represents a variable declaration (idu x = 10)."""
    def __init__(self, name_token, value):
        self.name = name_token.value
        self.value = value
        self.token = name_token

class PrintStatement(ASTNode):
    """Represents a print statement (helu expression)."""
    def __init__(self, expression):
        self.expression = expression

class BlockStatement(ASTNode):
    """Represents a block of statements ({ ... })."""
    def __init__(self, statements):
        self.statements = statements

class IfStatement(ASTNode):
    """Represents conditional statements."""
    def __init__(self, condition, then_branch, else_if_branches, else_branch):
        self.condition = condition
        self.then_branch = then_branch
        self.else_if_branches = else_if_branches
        self.else_branch = else_branch

class WhileStatement(ASTNode):
    """Represents a loop statement (tanka (condition) { ... })."""
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class AssignmentStatement(ASTNode):
    """Represents assigning a value to an existing variable (x = 5)."""
    def __init__(self, name_token, value):
        self.name = name_token.value
        self.value = value
        self.token = name_token

class FunctionDeclaration(ASTNode):
    """Represents a function definition."""
    def __init__(self, name_token, parameters, body):
        self.name = name_token.value
        self.parameters = parameters
        self.body = body

class ReturnStatement(ASTNode):
    """Represents returning a value from a function (koddu expression)."""
    def __init__(self, expression):
        self.expression = expression