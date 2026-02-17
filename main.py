#!/usr/bin/env python3
"""
Simple Calculator CLI - Created with Claude Code + NVIDIA NIM

A command-line calculator that performs basic arithmetic operations.

Usage:
    python main.py <number1> <operation> <number2>
    
Operations:
    + : Addition
    - : Subtraction
    * : Multiplication
    / : Division

Example:
    python main.py 10 + 5
    python main.py 20 / 4
"""

import sys
from typing import Union


def add(a: Union[int, float], b: Union[int, float]) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Return the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def calculate(a: Union[int, float], operation: str, b: Union[int, float]) -> float:
    """
    Perform a calculation based on the operation.
    
    Args:
        a: First number
        operation: Arithmetic operation (+, -, *, /)
        b: Second number
    
    Returns:
        Result of the calculation
    
    Raises:
        ValueError: If operation is invalid or division by zero
    """
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
        'x': multiply,  # Alternative for multiplication
        'X': multiply,
    }
    
    if operation not in operations:
        raise ValueError(f"Unknown operation: '{operation}'. Use +, -, *, or /")
    
    return operations[operation](a, b)


def main():
    """Main entry point for the calculator CLI."""
    print("🔢 Simple Calculator - Claude Code + NVIDIA NIM Demo")
    print("=" * 50)
    
    # Check command line arguments
    if len(sys.argv) != 4:
        print("Usage: python main.py <number1> <operation> <number2>")
        print("Example: python main.py 10 + 5")
        sys.exit(1)
    
    try:
        # Parse arguments
        num1 = float(sys.argv[1])
        operation = sys.argv[2]
        num2 = float(sys.argv[3])
        
        # Calculate
        result = calculate(num1, operation, num2)
        
        # Display result
        print(f"\n{num1} {operation} {num2} = {result}")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
