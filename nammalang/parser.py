# nammalang/parser.py

from nammalang.token import Token
from nammalang.shared import TokenType
from nammalang.ast import (
    Program, Literal, Identifier, BinaryExpression, VariableDeclaration, 
    PrintStatement, BlockStatement, IfStatement, WhileStatement, AssignmentStatement,
    FunctionDeclaration, ReturnStatement, FunctionCall, ASTNode
)

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.token_index = 0
        self.current_token = self.tokens[0] if self.tokens else None

    def error(self, message):
        line = self.current_token.line if self.current_token else '?'
        raise Exception(f'Parser Error on Line {line}: {message} at token {self.current_token}')

    def eat(self, token_type):
        """Consume the current token if it matches the expected type, then advance."""
        if self.current_token and self.current_token.type == token_type:
            self.token_index += 1
            if self.token_index < len(self.tokens):
                self.current_token = self.tokens[self.token_index]
            else:
                self.current_token = None
        else:
            self.error(f"Expected token type {token_type}, but found {self.current_token.type}")

    def peek(self, offset=1):
        """Look ahead without consuming the token."""
        peek_index = self.token_index + offset
        if peek_index < len(self.tokens):
            return self.tokens[peek_index]
        return Token(TokenType.EOF, line=None)

    # --- Core Grammar Rules ---

    def parse_program(self):
        self.eat(TokenType.NAMASKARA)
        
        statements = []
        while self.current_token and self.current_token.type != TokenType.VANDANEGALU:
            statements.append(self.declaration())

        self.eat(TokenType.VANDANEGALU)
        self.eat(TokenType.EOF)
        return Program(statements)

    def declaration(self):
        if self.current_token.type == TokenType.IDU:
            return self.var_declaration()
        if self.current_token.type == TokenType.MADU:
            return self.func_declaration()
        
        # If it's not IDU or MADU, assume it's a statement/expression
        try:
            return self.statement()
        except Exception as e:
            # If statement fails, synchronize by consuming the token to prevent infinite loop
            self.error(f"Syntax Error in declaration: {e}") 
            # Note: For a toy language, just let the error halt, but ensure parsing doesn't loop
            raise e

    def var_declaration(self):
        self.eat(TokenType.IDU)
        name_token = self.current_token
        self.eat(TokenType.IDENTIFIER)
        
        self.eat(TokenType.ASSIGN)
        value = self.expression()
        
        return VariableDeclaration(name_token, value)

    # nammalang/parser.py (Inside func_declaration)

    def func_declaration(self):
        self.eat(TokenType.MADU)
        name_token = self.current_token
        self.eat(TokenType.IDENTIFIER)
        
        self.eat(TokenType.OPEN_PAREN)
        parameters = []
        if self.current_token.type != TokenType.CLOSE_PAREN:
            # 1. Parse the first parameter
            parameters.append(self.current_token)
            self.eat(TokenType.IDENTIFIER)
            
            # 2. Loop for subsequent parameters (separated by ASSIGN '=')
            while self.current_token.type == TokenType.ASSIGN: 
                self.eat(TokenType.ASSIGN) 
                parameters.append(self.current_token)
                self.eat(TokenType.IDENTIFIER)

        self.eat(TokenType.CLOSE_PAREN)
        
        body = BlockStatement(self.block_statements())
        return FunctionDeclaration(name_token, parameters, body)
        
    def statement(self):
        if self.current_token.type == TokenType.HELU:
            return self.print_statement()
        if self.current_token.type == TokenType.OPEN_BRACE:
            return BlockStatement(self.block_statements())
        if self.current_token.type == TokenType.ONDHU_VELA:
            return self.if_statement()
        if self.current_token.type == TokenType.TANKA:
            return self.while_statement()
        if self.current_token.type == TokenType.KODDU:
            return self.return_statement()
        
        return self.assignment_or_expression_statement()
    
    def block_statements(self):
        """Internal helper to consume all statements inside a block."""
        self.eat(TokenType.OPEN_BRACE)
        statements = []
        while self.current_token and self.current_token.type != TokenType.CLOSE_BRACE:
            statements.append(self.declaration())
        self.eat(TokenType.CLOSE_BRACE)
        return statements

    def print_statement(self):
        self.eat(TokenType.HELU)
        expression = self.expression()
        return PrintStatement(expression)

    def assignment_or_expression_statement(self):
        # Check if it's an assignment (IDENTIFIER followed by ASSIGN)
        if self.current_token.type == TokenType.IDENTIFIER and self.peek().type == TokenType.ASSIGN:
            name_token = self.current_token
            self.eat(TokenType.IDENTIFIER)
            self.eat(TokenType.ASSIGN)
            value = self.expression()
            return AssignmentStatement(name_token, value)
        
        # Otherwise, it's a general expression statement (e.g., function call)
        expr = self.expression()
        return expr 

    # --- Expression Rules (Precedence) ---
    # The fix is ensuring that each function calls the NEXT one in the chain,
    # preventing infinite loops at the primary level.

    def expression(self):
        return self.equality()

    def equality(self):
        return self._left_associative_binary(self.comparison, [TokenType.EQUAL_EQUAL])

    def comparison(self):
        return self._left_associative_binary(self.term, [TokenType.LESS_THAN, TokenType.GREATER_THAN])

    def term(self):
        return self._left_associative_binary(self.factor, [TokenType.PLUS, TokenType.MINUS])

    def factor(self):
        return self._left_associative_binary(self.unary, [TokenType.MULTIPLY, TokenType.DIVIDE])
    
    def unary(self):
        return self.call()

    def call(self):
        expr = self.primary()
        
        while self.current_token.type == TokenType.OPEN_PAREN:
            self.eat(TokenType.OPEN_PAREN)
            arguments = []
            if self.current_token.type != TokenType.CLOSE_PAREN:
                arguments.append(self.expression())
                # Handle arguments separated by ASSIGN token
                while self.current_token.type == TokenType.ASSIGN: 
                    self.eat(TokenType.ASSIGN)
                    arguments.append(self.expression())

            self.eat(TokenType.CLOSE_PAREN)

            if isinstance(expr, Identifier):
                expr = FunctionCall(expr.token, arguments)
            else:
                self.error("Can only call functions and variables.")
                
        return expr

    def primary(self):
        """The lowest level of precedence, consuming identifiers and literals."""
        token = self.current_token
        
        if token.type in [TokenType.NUMBER, TokenType.STRING]:
            self.eat(token.type)
            return Literal(token)
        
        if token.type in [TokenType.SARI, TokenType.TAPPU]:
            self.eat(token.type)
            value = True if token.type == TokenType.SARI else False
            return Literal(Token(token.type, value=value))
            
        if token.type == TokenType.IDENTIFIER:
            self.eat(TokenType.IDENTIFIER)
            return Identifier(token)
        
        if token.type == TokenType.OPEN_PAREN:
            self.eat(TokenType.OPEN_PAREN)
            expr = self.expression()
            self.eat(TokenType.CLOSE_PAREN)
            return expr
        
        # CRITICAL: If no primary token is found, recursion must stop.
        self.error(f"Expected literal, identifier, or '(', found {token.type}")

    def _left_associative_binary(self, higher_precedence_fn, token_types):
        """Helper for parsing left-associative binary operators."""
        # Calls the next highest precedence function to get the left operand
        node = higher_precedence_fn() 
        
        # If the current token matches the binary operator type, loop and build the AST node
        while self.current_token and self.current_token.type in token_types:
            op_token = self.current_token
            self.eat(op_token.type) # Consume the operator
            right = higher_precedence_fn() # Get the right operand (next function call)
            node = BinaryExpression(node, op_token, right)
            
        return node
    
    # --- Control Flow Statement Parsers ---

    def if_statement(self):
        self.eat(TokenType.ONDHU_VELA)
        self.eat(TokenType.OPEN_PAREN)
        condition = self.expression()
        self.eat(TokenType.CLOSE_PAREN)

        then_branch = self.block_statements()
        
        else_if_branches = []
        while self.current_token.type == TokenType.ILLA_ANDRE:
            self.eat(TokenType.ILLA_ANDRE)
            self.eat(TokenType.OPEN_PAREN)
            elif_condition = self.expression()
            self.eat(TokenType.CLOSE_PAREN)
            elif_branch = self.block_statements()
            else_if_branches.append((elif_condition, BlockStatement(elif_branch)))
            
        else_branch = None
        if self.current_token.type == TokenType.ILLA:
            self.eat(TokenType.ILLA)
            else_branch = BlockStatement(self.block_statements())
            
        return IfStatement(condition, BlockStatement(then_branch), else_if_branches, else_branch)

    def while_statement(self):
        self.eat(TokenType.TANKA)
        self.eat(TokenType.OPEN_PAREN)
        condition = self.expression()
        self.eat(TokenType.CLOSE_PAREN)
        body = BlockStatement(self.block_statements())
        return WhileStatement(condition, body)

    def return_statement(self):
        self.eat(TokenType.KODDU)
        expr = None
        if self.current_token.type != TokenType.CLOSE_BRACE and self.current_token.type != TokenType.VANDANEGALU:
            expr = self.expression()
        return ReturnStatement(expr)

    # --- Main Entry Point ---

    def parse(self):
        return self.parse_program()