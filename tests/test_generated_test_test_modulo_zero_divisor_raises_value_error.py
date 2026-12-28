import pytest
from calculator import modulo

def test_modulo_zero_divisor_raises_value_error():
    """Verify that modulo raises ValueError when divisor is zero."""
    with pytest.raises(ValueError) as excinfo:
        modulo(5, 0)
    assert str(excinfo.value) == "Cannot modulo by zero"
