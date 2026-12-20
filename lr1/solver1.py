import math

def solve(a: float, b: float, c: float) -> tuple[float, float, float, float] | tuple[float, float]:
    if a == 0:
        raise ValueError("a cannot be 0")
    d = b * b - 4 * a * c
    if d < 0:
        raise ValueError("No real roots")
    fx1 = (-b - math.sqrt(d)) / (2 * a)
    fx2 = (-b + math.sqrt(d)) / (2 * a)

    ans = tuple()
    if fx1 > 0:
        x1 = math.sqrt(fx1)
        ans += (x1, -x1)
    if fx2 > 0:
        x2 = math.sqrt(fx2)
        ans += (x2, -x2)

    return tuple(sorted(set(ans)))
