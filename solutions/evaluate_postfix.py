"""Evaluate arithmetic expressions written in Reverse Polish Notation."""
def evaluate_postfix(tokens):
    stack = []
    operators = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
                 "*": lambda a, b: a * b, "/": lambda a, b: int(a / b)}
    for token in tokens:
        if token in operators:
            if len(stack) < 2:
                raise ValueError("malformed postfix expression")
            right, left = stack.pop(), stack.pop()
            if token == "/" and right == 0:
                raise ZeroDivisionError("division by zero")
            stack.append(operators[token](left, right))
        else:
            try:
                stack.append(int(token))
            except (TypeError, ValueError):
                raise ValueError("tokens must be integers or supported operators")
    if len(stack) != 1:
        raise ValueError("malformed postfix expression")
    return stack[0]
