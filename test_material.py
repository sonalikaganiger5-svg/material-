
from material import calculate_material

def test_material():
    assert calculate_material(100, 500) == 50

def test_zero_bottles():
    assert calculate_material(0, 500) == 0

def test_another_value():
    assert calculate_material(20, 250) == 5
