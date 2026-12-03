import pytest
from calculator import add, multiply, subtract, divide
def test_add():
    assert add(3, 5) == 8
def test_subtract():
    assert subtract(10, 4) == 6
def test_multiply():
    assert multiply(3, 5) == 15
def test_divide():
    assert divide(10, 2) == 5