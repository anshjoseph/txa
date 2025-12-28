from lexer.token_type import TokenType, KEYWORD, SYMBOL
import re

class Token:
    def __init__(self, val:str, token:TokenType):
        self.val = val
        self.token_type = token
    def get_token_type(self):
        return self.token_type
    def __repr__(self):
        return f"[VAL : {self.val}, TYPE : {self.token_type}]"

class Lexer:
    def __init__(self, src:str):
        self._src = src
        self._pos = 0
        self._curr_char = self._src[self._pos]
    def get_curr_char(self):
        return self._curr_char
    
    def advance(self):
        self._pos += 1
        if len(self._src) > self._pos:
            self._curr_char = self._src[self._pos]
        else:
            self._curr_char = None
    

    def is_white_space(self):
        return self.get_curr_char() in [" ", "\n", "\t", "\r"]
    
    def escape_whitespace(self):
        while True:
            if self.is_white_space():
                self.advance()
            else:
                break
    
    def is_digit(self):
        try:
            return re.match(r"[0-9]", self.get_curr_char())
        except:
            return False
    def is_letter(self):
        try:
            return re.match(r"[a-zA-Z]", self.get_curr_char())
        except:
            return False
    def get_pos(self):
        return self._pos
    
    def get_token_val(self, start:int):
        return self._src[start:self.get_pos()]


    def eat_quote(self):
        if self.get_curr_char() == "\"":
            self.advance()
        else:
            raise SyntaxError(f"Unterminated string at position {self._pos}")
    def peek(self):
        if self._pos + 1 < len(self._src):
            return self._src[self._pos + 1]
        return None

    def get_token(self):
        while self.get_curr_char() != None:
            if self.is_white_space():
                self.escape_whitespace()
                continue

            # -----------------------------
            # Strings
            # -----------------------------
            if self.get_curr_char() == "\"":
                self.advance()  # skip opening "
                start = self.get_pos()
                while self.get_curr_char() is not None and self.get_curr_char() != "\"":
                    self.advance()
                token_val = self.get_token_val(start)
                self.eat_quote()  # consume closing "
                yield Token(val=token_val, token=TokenType.STRING)
                continue

            # -----------------------------
            # Letters / Keywords / Identifiers
            # -----------------------------
            if self.is_letter():
                start = self.get_pos()
                while self.get_curr_char() is not None and (self.is_digit() or self.is_letter()):
                    self.advance()
                token_val = self.get_token_val(start)
                token_type = KEYWORD.get(token_val)
                if token_type is not None:
                    yield Token(val=token_val, token=token_type)
                else:
                    yield Token(val=token_val, token=TokenType.IDENTIFIER)
                continue

            # -----------------------------
            # Numbers / Floats
            # -----------------------------
            if self.is_digit():
                start = self.get_pos()
                float_val = False
                while self.get_curr_char() is not None and (self.is_digit() or self.get_curr_char() == "."):
                    if self.get_curr_char() == ".":
                        if float_val:
                            raise SyntaxError("Invalid number format: multiple dots")
                        float_val = True
                    self.advance()
                token_val = self.get_token_val(start)
                if float_val:
                    yield Token(val=token_val, token=TokenType.FLOAT_NUMBER)
                else:
                    yield Token(val=token_val, token=TokenType.NUMBER)
                continue
            # -----------------------------
            # Handle single-line comments //
            # -----------------------------
            if self.get_curr_char() == "/" and self.peek() == "/":
                self.advance()
                self.advance()
                while self.get_curr_char() is not None and self.get_curr_char() != "\n":
                    self.advance()
                continue

            # -----------------------------
            # Symbols
            # -----------------------------
            token_type = SYMBOL.get(self.get_curr_char())
            if token_type is not None:
                yield Token(self.get_curr_char(), token_type)
                self.advance()
                continue

            # Unknown character
            raise SyntaxError(f"Unknown character '{self.get_curr_char()}' at pos {self._pos}")

        yield Token("EOF", TokenType.EOF)    
    def get_list_of_token(self):
        ret = []
        for token in self.get_token():
            ret.append(token)
        return ret