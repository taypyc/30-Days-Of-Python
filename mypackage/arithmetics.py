def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


def subtract(a, b):
    return (a - b)


def multiple(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def remainder(a, b):
    if b == 0:
        raise ValueError("Cannot compute remainder with zero divisor")
    return a % b


def power(a, b):
    return a ** b
