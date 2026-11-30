"""Custom module containing reusable mathematical functions."""

import math


def factorial(number):
    if not isinstance(number, int) or number < 0:
        raise ValueError("Factorial requires a non-negative integer.")
    return math.factorial(number)


def compound_amount(principal, annual_rate, years, compounds_per_year=1):
    if principal < 0 or annual_rate < 0 or years < 0:
        raise ValueError("Principal, rate, and time cannot be negative.")
    if compounds_per_year <= 0:
        raise ValueError("Compounding frequency must be greater than zero.")
    return principal * (1 + annual_rate / (100 * compounds_per_year)) ** (compounds_per_year * years)


def trig_value(function, angle_degrees):
    angle = math.radians(angle_degrees)
    functions = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
    if function not in functions:
        raise ValueError("Supported functions are sin, cos, and tan.")
    if function == "tan" and math.isclose(math.cos(angle), 0.0, abs_tol=1e-12):
        raise ValueError("Tangent is undefined for this angle.")
    return functions[function](angle)


def area_circle(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * radius ** 2


def area_rectangle(length, width):
    if length < 0 or width < 0:
        raise ValueError("Length and width cannot be negative.")
    return length * width


def area_triangle(base, height):
    if base < 0 or height < 0:
        raise ValueError("Base and height cannot be negative.")
    return 0.5 * base * height


if __name__ == "__main__":
    print("math_utils module is ready to be imported.")
