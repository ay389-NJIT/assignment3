""" 
tests/test_operations.py 

Unit tests for the Operations class using pytest parameterization.
Tests cover addition, subtraction, multiplication, and division with various input scenarios.
"""

import pytest
from typing import Union
from app.operations import Operations

# Type alias for int or float
Number = Union[int, float]

# ---------------------------------------------
# Unit Tests for 'addition' Method
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),           # Positive integers
        (0, 0, 0),           # Zeros
        (-1, 1, 0),          # Negative and positive
        (2.5, 3.5, 6.0),     # Positive floats
        (-2.5, 3.5, 1.0),    # Negative and positive floats
    ],
    ids=[
        "add_two_positive_integers",
        "add_two_zeros",
        "add_negative_and_positive_integer",
        "add_two_positive_floats",
        "add_negative_float_and_positive_float",
    ]
)
def test_addition(a: Number, b: Number, expected: Number) -> None:
    """
    Test addition method with various inputs.
    """
    result = Operations.addition(a, b)
    assert result == expected, f"Expected addition({a}, {b}) to be {expected}, but got {result}"

# ---------------------------------------------
# Unit Tests for 'subtraction' Method
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),           # Positive integers
        (0, 0, 0),           # Zeros
        (-5, -3, -2),        # Negative integers
        (10.5, 5.5, 5.0),    # Positive floats
        (-10.5, -5.5, -5.0), # Negative floats
    ],
    ids=[
        "subtract_smaller_positive_integer_from_larger",
        "subtract_two_zeros",
        "subtract_negative_integer_from_negative_integer",
        "subtract_two_positive_floats",
        "subtract_two_negative_floats",
    ]
)
def test_subtraction(a: Number, b: Number, expected: Number) -> None:
    """
    Test subtraction method with various inputs.
    """
    result = Operations().subtraction(a, b)
    assert result == expected, f"Expected subtraction({a}, {b}) to be {expected}, but got {result}"

# ---------------------------------------------
# Unit Tests for 'multiplication' Method
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),           # Positive integers
        (0, 10, 0),          # Zero with positive
        (-2, -3, 6),         # Negative integers
        (2.5, 4.0, 10.0),    # Positive floats
        (-2.5, 4.0, -10.0),  # Negative and positive floats
    ],
    ids=[
        "multiply_two_positive_integers",
        "multiply_zero_with_positive_integer",
        "multiply_two_negative_integers",
        "multiply_two_positive_floats",
        "multiply_negative_float_with_positive_float",
    ]
)
def test_multiplication(a: Number, b: Number, expected: Number) -> None:
    """
    Test multiplication method with various inputs.
    """
    result = Operations.multiplication(a, b)
    assert result == expected, f"Expected multiplication({a}, {b}) to be {expected}, but got {result}"

# ---------------------------------------------
# Unit Tests for 'division' Method
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (6, 3, 2.0),           # Positive integers
        (-6, -3, 2.0),         # Negative integers
        (6.0, 3.0, 2.0),       # Positive floats
        (-6.0, 3.0, -2.0),     # Negative and positive floats
        (0, 5, 0.0),            # Zero dividend
    ],
    ids=[
        "divide_two_positive_integers",
        "divide_two_negative_integers",
        "divide_two_positive_floats",
        "divide_negative_float_by_positive_float",
        "divide_zero_by_positive_integer",
    ]
)
def test_division(a: Number, b: Number, expected: float) -> None:
    """
    Test division method with various inputs.
    """
    result = Operations.division(a, b)
    assert result == expected, f"Expected division({a}, {b}) to be {expected}, but got {result}"

# ---------------------------------------------
# Negative Test: Division by Zero
# ---------------------------------------------

@pytest.mark.parametrize(
    "a, b",
    [
        (1, 0),    # Positive dividend
        (-1, 0),   # Negative dividend
        (0, 0),    # Zero dividend
    ],
    ids=[
        "divide_positive_dividend_by_zero",
        "divide_negative_dividend_by_zero",
        "divide_zero_by_zero",
    ]
)
def test_division_by_zero(a: Number, b: Number) -> None:
    """
    Test that division by zero raises ValueError.
    """
    # Verify ValueError is raised with correct message
    with pytest.raises(ValueError, match="Division by zero is not allowed.") as excinfo:
        Operations.division(a, b)
    
    assert "Division by zero is not allowed." in str(excinfo.value), \
        f"Expected error message 'Division by zero is not allowed.', but got '{excinfo.value}'"