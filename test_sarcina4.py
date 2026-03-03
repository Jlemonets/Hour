from custom_math import CustomMath


class TestSarcina4:
    """Sarcina 4: assertTrue / assertFalse"""

    def test_sum_2_2_is_true(self):
        assert (CustomMath.sum(2, 2) == 4) is True

    def test_sum_1_1_is_not_3(self):
        assert (CustomMath.sum(1, 1) == 3) is False

    def test_division_10_2_is_true(self):
        assert (CustomMath.division(10, 2) == 5) is True

    def test_division_9_3_is_not_4(self):
        assert (CustomMath.division(9, 3) == 4) is False
