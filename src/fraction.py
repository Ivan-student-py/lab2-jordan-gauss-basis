import math


class Fraction:
    def __init__(self, numerator: int, denominator: int = 1):
        """Создаёт несократимую дробь"""

        if denominator == 0:
            raise ZeroDivisionError("Знаменатель не может быть нулём")

        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        g = math.gcd(abs(numerator), denominator)
        self._num = numerator // g
        self._den = denominator // g
        if self._num == 0:
            self._den = 1

    def __add__(self, other):
        other = self._to_fraction(other)
        num = self._num * other._den + other._num * self._den
        den = self._den * other._den
        return Fraction(num, den)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        other = self._to_fraction(other)
        num = self._num * other._den - other._num * self._den
        den = self._den * other._den
        return Fraction(num, den)

    def __rsub__(self, other):
        other = self._to_fraction(other)
        num = other._num * self._den - self._num * other._den
        den = other._den * self._den
        return Fraction(num, den)

    def __mul__(self, other):
        other = self._to_fraction(other)
        num = self._num * other._num
        den = self._den * other._den
        return Fraction(num, den)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        other = self._to_fraction(other)
        if other._num == 0:
            raise ZeroDivisionError("Деление на ноль")
        num = self._num * other._den
        den = self._den * other._num
        return Fraction(num, den)

    def __rtruediv__(self, other):
        if self._num == 0:
            raise ZeroDivisionError("Деление на ноль")
        other = self._to_fraction(other)
        num = other._num * self._den
        den = other._den * self._num
        return Fraction(num, den)

    @staticmethod
    def _to_fraction(value):
        """int -> Fraction"""
        if isinstance(value, Fraction):
            return value
        elif isinstance(value, int):
            return Fraction(value)
        else:
            raise TypeError(f"Неподдерживаемый тип: {type(value)}")

    def __eq__(self, other):
        other = self._to_fraction(other)
        return self._num == other._num and self._den == other._den

    def __lt__(self, other):
        other = self._to_fraction(other)
        return self._num * other._den < other._num * self._den

    def __le__(self, other):
        return self < other or self == other

    def __gt__(self, other):
        return not (self <= other)

    def __ge__(self, other):
        return not (self < other)

    def __abs__(self):
        return Fraction(abs(self._num), self._den)

    def __str__(self):
        if self._den == 1:
            return str(self._num)
        else:
            return f"{self._num}/{self._den}"

    def __repr__(self):
        return f"Fraction({self._num}, {self._den})"


# if __name__ == "__main__":
#     a = Fraction(6, 4)
#     print(a)

#     b = Fraction(1, 3)
#     c = a + b
#     print(c)

#     d = a + 1
#     print(d)

#     e = Fraction(-5, 3)
#     print(abs(e))

#     print(Fraction(2, 4) == Fraction(1, 2))
#     print(Fraction(0) == 0)
