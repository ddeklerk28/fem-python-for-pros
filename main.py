from functools import wraps

def log_invocations(func):
    print(f"Decorating {func.__name__}")

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__}")
        return func(*args, **kwargs)

    return wrapper

@log_invocations
def add(a, b):
    return a + b

# print(add(1, 2))

numbers = [1, 2, 3, 4, 5]
doubled = (n * 2 for n in numbers)

numbers.append(6)
print(next(doubled))
print(next(doubled))
print(next(doubled))
print(next(doubled))
print(next(doubled))
print(next(doubled))
