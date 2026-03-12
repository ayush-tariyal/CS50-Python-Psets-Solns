from fuel import convert, gauge
import pytest

def test_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
        
def test_value_error():
    with pytest.raises(ValueError):
        convert("a/4")