# Operations.py - Contains the Operations class with static methods for basic math operations.

class Operations:
    """
    Container for basic math operations using static methods.
    No instance needed to perform operations.
    """

    @staticmethod
    def addition(a: float, b: float) -> float:
        """
        Returns sum of a and b.
        Example: Operations.addition(5.0, 3.0) returns 8.0.
        """
        return a + b

    @staticmethod
    def subtraction(a: float, b: float) -> float:
        """
        Returns difference of a and b.
        Example: Operations.subtraction(10.0, 4.0) returns 6.0.
        """
        return a - b

    @staticmethod
    def multiplication(a: float, b: float) -> float:
        """
        Returns product of a and b.
        Example: Operations.multiplication(2.0, 3.0) returns 6.0.
        """
        return a * b

    @staticmethod
    def division(a: float, b: float) -> float:
        """
        Returns quotient of a and b.
        Raises ValueError if b is zero.
        Example: Operations.division(10.0, 2.0) returns 5.0.
        """
        if b == 0:
            # Prevent division by zero
            raise ValueError("Division by zero is not allowed.")
        return a / b