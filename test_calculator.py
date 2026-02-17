"""
Unit tests for the Simple Calculator

Run with: python -m pytest test_calculator.py -v
"""

import pytest
from main import add, subtract, multiply, divide, calculate, calculate as calc


class TestAddition:
    """Tests for addition operation."""
    
    def test_add_positive_numbers(self):
        assert add(2, 3) == 5
        assert add(10, 20) == 30
    
    def test_add_negative_numbers(self):
        assert add(-2, -3) == -5
        assert add(-10, -20) == -30
    
    def test_add_mixed_numbers(self):
        assert add(-2, 3) == 1
        assert add(10, -5) == 5
    
    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0
        assert abs(add(0.1, 0.2) - 0.3) < 1e-10


class TestSubtraction:
    """Tests for subtraction operation."""
    
    def test_subtract_positive(self):
        assert subtract(5, 3) == 2
        assert subtract(10, 20) == -10
    
    def test_subtract_negative(self):
        assert subtract(-5, -3) == -2
        assert subtract(-10, -20) == 10
    
    def test_subtract_floats(self):
        assert subtract(5.5, 2.5) == 3.0


class TestMultiplication:
    """Tests for multiplication operation."""
    
    def test_multiply_positive(self):
        assert multiply(2, 3) == 6
        assert multiply(10, 5) == 50
    
    def test_multiply_by_zero(self):
        assert multiply(100, 0) == 0
        assert multiply(0, 50) == 0
    
    def test_multiply_negative(self):
        assert multiply(-2, 3) == -6
        assert multiply(-2, -3) == 6


class TestDivision:
    """Tests for division operation."""
    
    def test_divide_positive(self):
        assert divide(10, 2) == 5
        assert divide(100, 4) == 25
    
    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="divide by zero"):
            divide(10, 0)
    
    def test_divide_negative(self):
        assert divide(-10, 2) == -5
        assert divide(-10, -2) == 5
    
    def test_divide_floats(self):
        assert divide(7, 2) == 3.5


class TestCalculate:
    """Integration tests for the calculate function."""
    
    def test_calculate_addition(self):
        assert calc(10, '+', 5) == 15
    
    def test_calculate_subtraction(self):
        assert calc(10, '-', 5) == 5
    
    def test_calculate_multiplication(self):
        assert calc(10, '*', 5) == 50
    
    def test_calculate_division(self):
        assert calc(10, '/', 2) == 5
    
    def test_calculate_invalid_operation(self):
        with pytest.raises(ValueError, match="Unknown operation"):
            calc(10, '%', 5)
    
    def test_calculate_division_by_zero(self):
        with pytest.raises(ValueError, match="divide by zero"):
            calc(10, '/', 0)
    
    def test_alternative_multiplication_symbol(self):
        assert calc(5, 'x', 3) == 15
        assert calc(5, 'X', 3) == 15


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
