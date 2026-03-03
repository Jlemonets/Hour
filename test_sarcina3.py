import pytest
from custom_math import CustomMath


class TestSarcina3:
    """Sarcina 3: Teste parametrizate"""

    @pytest.mark.parametrize("x, y, expected", [
        (1, 1, 2),
        (-1, 1, 0),
        (10, 15, 25),
    ])
    def test_sum_parameterized(self, x, y, expected):
        assert CustomMath.sum(x, y) == expected

    @pytest.mark.parametrize("x, y", [
        (0, 0),
        (5, 0),
        (-3, 0),
    ])
    def test_division_by_zero_parameterized(self, x, y):
        with pytest.raises(ValueError, match="devider is 0"):
            CustomMath.division(x, y)

    @pytest.mark.parametrize("x, y, expected", [
        (10, 2, 5),
        (7, 3, 2),
        (-7, 2, -3),
    ])
    def test_division_parameterized(self, x, y, expected):
        assert CustomMath.division(x, y) == expected
