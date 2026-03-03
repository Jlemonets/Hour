from custom_math import CustomMath


class TestSarcina1:
    """Sarcina 1: testSum"""

    def test_sum_1_3(self):
        assert CustomMath.sum(1, 3) == 4

    def test_sum_0_0(self):
        assert CustomMath.sum(0, 0) == 0
