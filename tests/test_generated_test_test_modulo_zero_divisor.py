import pytest
from calculator import modulo

def test_modulo_zero_divisor():
    with pytest.raises(ValueError, match="Cannot modulo by zero"):
        modulo(10, 0)
