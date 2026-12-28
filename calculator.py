# def add(a, b):
#     return a + b


# def subtract(a, b):
#     return a - b


# def multiply(a, b):
#     return a * b


# def power(a, b):
#     return a ** b


# def divide(a, b):
#     if b == 0:
#         raise ValueError("Cannot divide by zero")
#     return a / b


# def factorial(n):
#     if not isinstance(n, int):
#         raise TypeError("Input must be an integer")

#     if n < 0:
#         raise ValueError("Factorial is not defined for negative numbers")

#     if n == 0 or n == 1:
#         return 1

#     result = 1
#     for i in range(2, n + 1):
#         result *= i

#     return result


# def is_prime(n):
#     if not isinstance(n, int):
#         raise TypeError("Input must be an integer")

#     if n < 2:
#         return False

#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False

#     return True


# def fibonacci(n):
#     if not isinstance(n, int):
#         raise TypeError("Input must be an integer")

#     if n < 0:
#         raise ValueError("Input cannot be negative")

#     if n == 0:
#         return 0

#     if n == 1:
#         return 1

#     a, b = 0, 1

#     for _ in range(2, n + 1):
#         a, b = b, a + b

#     return b
