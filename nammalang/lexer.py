# nammalang/lexer.py

from nammalang.token import Token # Corrected import
from nammalang.shared import TokenType, KEYWORDS # Corrected import

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[0] if self.text else None
        self.line = 1
        self.tokens = []

    def error(self, message="Invalid character"):
        raise Exception(f'Lexer Error on Line {self.line}: {message} at position {self.pos}')

    def advance(self):
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None

    def peek(self):
        peek_pos = self.pos + 1
        if peek_pos < len(self.text):
            return self.text[peek_pos]
        return None

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            if self.current_char == '\n':
                self.line += 1
            self.advance()

    def skip_comment(self):
        while self.current_char is not None and self.current_char != '\n':
            self.advance()
        self.skip_whitespace()

    def number(self):
        result = ''
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()

        if self.current_char == '.':
            result += self.current_char
            self.advance()
            while self.current_char is not None and self.current_char.isdigit():
                result += self.current_char
                self.advance()
            return Token(TokenType.NUMBER, float(result), self.line)
        
        return Token(TokenType.NUMBER, int(result), self.line)

    def string(self):
        self.advance()
        result = ''
        while self.current_char is not None and self.current_char != '"':
            result += self.current_char
            self.advance()
        
        if self.current_char is None:
            self.error("Unterminated string literal")
            
        self.advance()
        return Token(TokenType.STRING, result, self.line)

    def _id(self):
        """Handle identifiers and reserved keywords."""
        result = ''
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            result += self.current_char
            self.advance()
            
        token_type = KEYWORDS.get(result, TokenType.IDENTIFIER)
        return Token(token_type, result, self.line)

    def get_next_token(self):
        while self.current_char is not None:
            self.skip_whitespace()

            if self.current_char is None: continue

            # Multi-character checks
            if self.current_char == '/' and self.peek() == '/':
                self.advance()
                self.advance()
                self.skip_comment()
                continue
            
            if self.current_char.isalpha() or self.current_char == '_':
                return self._id()

            if self.current_char.isdigit():
                return self.number()

            if self.current_char == '"':
                return self.string()
            
            # Simple single-character tokens
            if self.current_char == '=':
                if self.peek() == '=':
                    self.advance()
                    self.advance()
                    return Token(TokenType.EQUAL_EQUAL, '==', self.line)
                self.advance()
                return Token(TokenType.ASSIGN, '=', self.line)
            
            # Arithmetic/Comparison/Structure
            if self.current_char == '+': self.advance(); return Token(TokenType.PLUS, '+', self.line)
            if self.current_char == '-': self.advance(); return Token(TokenType.MINUS, '-', self.line)
            if self.current_char == '*': self.advance(); return Token(TokenType.MULTIPLY, '*', self.line)
            if self.current_char == '/': self.advance(); return Token(TokenType.DIVIDE, '/', self.line)
            if self.current_char == '<': self.advance(); return Token(TokenType.LESS_THAN, '<', self.line)
            if self.current_char == '>': self.advance(); return Token(TokenType.GREATER_THAN, '>', self.line)
            if self.current_char == '(': self.advance(); return Token(TokenType.OPEN_PAREN, '(', self.line)
            if self.current_char == ')': self.advance(); return Token(TokenType.CLOSE_PAREN, ')', self.line)
            if self.current_char == '{': self.advance(); return Token(TokenType.OPEN_BRACE, '{', self.line)
            if self.current_char == '}': self.advance(); return Token(TokenType.CLOSE_BRACE, '}', self.line)

            self.error(f"Unrecognized symbol: {self.current_char}")

        return Token(TokenType.EOF, value=None, line=self.line)

    def get_tokens(self):
        token = self.get_next_token()
        while token.type != TokenType.EOF:
            self.tokens.append(token)
            token = self.get_next_token()
        self.tokens.append(token)
        return self.tokens