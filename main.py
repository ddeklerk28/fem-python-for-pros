# class Section:
#     def __init__(self, label: str) -> None:
#         self.label = label
#
#     def __enter__(self) -> "Section":
#         print(f"--- {self.label} ---")
#         return self
#
#     def __exit__(self, exc_type, exc_value, traceback) -> None:
#         print(f"--- end {self.label} ---")
#
# with Section("tasky task"):
#     print("doing work")
#
# import time
# from contextlib import contextmanager
#
# @contextmanager
# def timer(label: str):
#     start = time.perf_counter()
#     try:
#         yield
#     finally:
#         elapsed_ms = (time.perf_counter() - start) * 1000
#         print(f"{label}: {elapsed_ms:.2f}ms")
#
# tasks = [{ "title": "task 1  "}, { "title": "TaSK 2"}]
# with timer("normalize task"):
#     normalized = [task["title"].lower().title().strip() for task in tasks]
#     print(normalized)
#
# # Functions are first class citizens
# def shout(text: str) -> str:
#     return f"{text.upper()}!"
#
# yell = shout
# print(yell("poooop"))
#
# # names and objects
# def change_name(_name: str) -> str:
#     print(_name, get_address(_name))
#     _name = "cheese"
#     print(_name, get_address(_name))
#     return _name
#
#
# def get_address(obj: object) -> str:
#     return hex(id(obj))
#
#
# name = "dirk"
#
# print(name, get_address(name))
# change_name(name)
# print(name, get_address(name))
#
# name = "apple"
# print(name, get_address(name))
# print("apple", get_address("apple"))

# Decorators
from functools import wraps
def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")
        print(args, kwargs)
        return func(*args, **kwargs)
    return wrapper

# @log_call
def normalize_title(title: str) -> str:
    return title.strip().title()

normalize_title = log_call(normalize_title)

print(normalize_title("jack ass"))
print(normalize_title.__name__)

# Decorator practice
def repeat(times: int):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)

            return result

        return wrapper

    return decorator

@repeat(3)
def greet(name: str):
    print(f"Hello, {name}!")

greet("Dirk")

def counter(total: int):
    def count(step: int):
        nonlocal total
        total = total + step

    return count

my_counter = counter(0)

