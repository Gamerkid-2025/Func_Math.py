import functools
import math

def log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Function {func.__name__} called with arguments {args} {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log
def add(x, y):
    return x + y

@log
def subtract(x, y):
    return x - y

@log
def multiply(x, y):
    return x * y

@log
def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y

@log
def power(x, y):
    return math.pow(x, y)

@log
def sqrt(x):
    if x < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(x)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run simple math functions with x and y.")
    parser.add_argument("--x", type=float, help="value for x (used for binary ops and sqrt)")
    parser.add_argument("--y", type=float, help="value for y (used for binary ops)")
    parser.add_argument("--prompt", action="store_true", help="prompt for x and y interactively")
    args = parser.parse_args()

    if args.prompt:
        try:
            x = float(input("Enter x: "))
            y = float(input("Enter y: "))
        except ValueError:
            print("Invalid input. Using defaults x=2, y=3.")
            x, y = 2.0, 3.0
    else:
        x = args.x if args.x is not None else 2.0
        y = args.y if args.y is not None else 3.0

    print(f"Using x={x}, y={y}")
    print("add(x,y) ->", add(x, y))
    print("subtract(x,y) ->", subtract(x, y))
    print("multiply(x,y) ->", multiply(x, y))
    print("divide(x,y) ->", divide(x, y))
    print("power(x,y) ->", power(x, y))
    try:
        print("sqrt(x) ->", sqrt(x))
    except ValueError as e:
        print("Caught error:", e)
