import pytest
from calculator import modulo

def test_modulo_negative_operands():
    """Verify that modulo handles negative operands correctly."""
    result = modulo(-5, 2)
    assert result == 1, f"Expected 1, got {result}"
