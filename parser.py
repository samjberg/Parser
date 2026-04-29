
add = lambda x,y: x + y
subtract = lambda x,y: x - y
multiply = lambda x,y: x * y
divide = lambda x,y: x / y
INVALID_TOKEN = 'aaggjekekddldlo933333333333333333344jsaase====__'

op_dct = {'+': add, '-': subtract, '*': multiply, '/': divide}
def evaluate(op: str, val1: str, val2: str):
    return op_dct[op](float(val1), float(val2))


class Parser:
    def __init__(self, text: str, token_separators:str|list[str]=''):
        self.pos = 0
        self.text = text
        self.token_separators = token_separators if token_separators else '<>()[]{}|\'"'
        self.operators = '+-*/'

        self.op_stack: list[str] = []
        self.val_stack: list[str] = []
        # self.token_separators += self.operators


    def ingest_space(self):
        while self.pos < len(self.text) and self.is_separator(self.text[self.pos]):
            self.pos += 1

    def get_token_at(self, pos):
        if pos >= len(self.text):
            return INVALID_TOKEN
        start = pos
        c = self.text[pos]
        while (not self.is_separator(c)) and (not self.is_operator(c)):
            pos += 1
            if pos >= len(self.text):
                break
            c = self.text[pos]
        if pos == start:
            if c in self.operators or not self.is_separator(c):
                return c
            # elif self.is_separator(c):
            return ''
        return self.text[start:pos]


    def read_token(self):
        try:
            token = self.get_token_at(self.pos)
        except Exception as e:
            return INVALID_TOKEN
        print(f'in read_token at pos: {self.pos}.  token: {token}')
        # if not self.text[self.pos] in self.operators:
        self.pos += len(token)
        return token

    def next_token(self):
        # print(f'before ingest pos: {self.pos}')
        self.ingest_space()
        self.get_token_at(self.pos)
        return self.read_token()

    def peek_next_operator(self):
        i = self.pos + 1
        for i in range(self.pos+1, len(self.text)):
            if self.is_operator(self.text[i]):
                return self.text[i]
        return ''



    def parse(self):

        length = len(self.text)
        tok = self.next_token()
        # print(f'tok: {tok}')
        if self.is_value(tok):
            self.val_stack.append(tok)
        else:
            self.op_stack.append(tok)

        while (len(self.val_stack) > 0) and (tok != INVALID_TOKEN):
            tok = self.next_token()
            if tok == INVALID_TOKEN:
                break
            # print(f'tok: {tok}')
            if self.is_value(tok):
                self.val_stack.append(tok)
                if len(self.val_stack) >= 2:
                    # op = self.op_stack.pop()
                    precedence = self.operators.index(self.op_stack[-1])
                    print(f'op: {self.op_stack[-1]}, precedence: {precedence}')
                    if precedence >= 2:
                        op = self.op_stack.pop()
                        y = self.val_stack.pop()
                        x = self.val_stack.pop()
                        val = evaluate(op, x, y)
                        # print(f'popped {x} and {y} off the stack, operated on them with {op} to get: {val}')
                        self.val_stack.append(val)
                    else:
                        #op is low precedence, so we peek ahead to see if the next operator has a higher precedence
                        next_op = self.next_token()
                        if not next_op or next_op == INVALID_TOKEN:
                            #next_op doesn't exist, so we are at the end of the string.
                            #run the original if case operation
                            op = self.op_stack.pop()
                            y = self.val_stack.pop()
                            x = self.val_stack.pop()
                            val = evaluate(op, x, y)
                            self.val_stack.append(val)
                            # break
                        else:
                            print(f'next_op: {next_op}, precedence: {self.operators.index(next_op)}')

                            if not self.is_operator(next_op):
                                raise ValueError(f'Error, expected operator.  Got: {next_op}')
                            next_precedence = self.operators.index(next_op)

                            if next_precedence > precedence:
                                y = self.next_token()
                                x = self.val_stack.pop()
                                val = evaluate(next_op, x, y)
                                self.val_stack.append(val)
            else:
                self.op_stack.append(tok)


        while (len(self.val_stack) >= 2) and (len(self.op_stack) >= 1):
            op = self.op_stack.pop()
            y = self.val_stack.pop()
            x = self.val_stack.pop()
            val = evaluate(op, x, y)
            self.val_stack.append(val)

        return self.val_stack[0]


    def is_operator(self, s: str):
        return s in self.operators


    def is_separator(self, s: str):
        if s.isspace():
            return True
        return s in self.token_separators

    def is_value(self, s: str):
        return not (self.is_operator(s) or self.is_separator(s))


with open('page.html', 'rb') as f:
    bytes_text = f.read()
    text = bytes_text.decode(errors='replace')



