import pytest
from custom_math import CustomMath


class TestSarcina2:
    """Sarcina 2: testDivisionByZero"""

    def test_division_0_0_throws(self):
        with pytest.raises(ValueError, match="devider is 0"):
            CustomMath.division(0, 0)

    def test_division_5_0_throws(self):
        with pytest.raises(ValueError, match="devider is 0"):
            CustomMath.division(5, 0)

    def test_division_1_1(self):
        assert CustomMath.division(1, 1) == 1
