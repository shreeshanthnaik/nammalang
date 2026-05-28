# nammalang/token.py

class Token:
    def __init__(self, type, value=None, line=None):
        self.type = type
        self.value = value
        self.line = line

    def __repr__(self):
        if self.value is not None:
            return f'Token({self.type}, {repr(self.value)}, Line {self.line})'
        return f'Token({self.type}, Line {self.line})'