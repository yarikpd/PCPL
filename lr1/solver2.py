import math

class Solver:
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c

    def solve(self) -> tuple[float, float, float, float] | tuple[int, int]:
        if self.a == 0:
            raise ValueError("a cannot be 0")
        d = self.b * self.b - 4 * self.a * self.c
        if d < 0:
            raise ValueError("No real roots")
        fx1 = (-self.b - math.sqrt(d)) / (2 * self.a)
        fx2 = (-self.b + math.sqrt(d)) / (2 * self.a)

        ans = tuple()
        if fx1 > 0:
            x1 = math.sqrt(fx1)
            ans += (x1, -x1)
        if fx2 > 0:
            x2 = math.sqrt(fx2)
            ans += (x2, -x2)

        return tuple(sorted(set(ans)))
        