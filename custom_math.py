import math


class CustomMath:
    @staticmethod
    def sum(x, y):
        return x + y

    @staticmethod
    def division(x, y):
        if y == 0:
            raise ValueError("devider is 0")
        return math.trunc(x / y)
