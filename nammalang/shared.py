# nammalang/shared.py

class TokenType:
    # Keywords
    NAMASKARA = 'KW_NAMASKARA'
    VANDANEGALU = 'KW_VANDANEGALU'
    IDU = 'KW_IDU'
    HELU = 'KW_HELU'
    ONDHU_VELA = 'KW_ONDHU_VELA' # ondhuvela
    ILLA_ANDRE = 'KW_ILLA_ANDRE' # illaandre
    ILLA = 'KW_ILLA'
    TANKA = 'KW_TANKA'
    SARI = 'KW_SARI'
    TAPPU = 'KW_TAPPU'
    MADU = 'KW_MADU'
    KODDU = 'KW_KODDU'

    # Data Types
    IDENTIFIER = 'IDENTIFIER'
    NUMBER = 'NUMBER'
    STRING = 'STRING'

    # Operators and Structure
    ASSIGN = 'ASSIGN'     # =
    PLUS = 'PLUS'         # +
    MINUS = 'MINUS'       # -
    MULTIPLY = 'MULTIPLY' # *
    DIVIDE = 'DIVIDE'     # /
    EQUAL_EQUAL = 'EQ_EQ' # ==
    LESS_THAN = 'LT'      # <
    GREATER_THAN = 'GT'   # >
    OPEN_PAREN = 'L_PAREN' # (
    CLOSE_PAREN = 'R_PAREN' # )
    OPEN_BRACE = 'L_BRACE'  # {
    CLOSE_BRACE = 'R_BRACE' # }
    EOF = 'EOF'

KEYWORDS = {
    'namaskara': TokenType.NAMASKARA,
    'vandanegalu': TokenType.VANDANEGALU,
    'idu': TokenType.IDU,
    'helu': TokenType.HELU,
    'ondhuvela': TokenType.ONDHU_VELA,
    'illaandre': TokenType.ILLA_ANDRE,
    'illa': TokenType.ILLA,
    'tanka': TokenType.TANKA,
    'sari': TokenType.SARI,
    'tappu': TokenType.TAPPU,
    'madu': TokenType.MADU,
    'koddu': TokenType.KODDU,
}