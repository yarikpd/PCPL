import math
from itertools import chain


def get_discriminant(a: float, b: float, c: float) -> float:
    return b * b - 4 * a * c


def get_quadratic_roots(a: float, b: float, c: float) -> tuple[float, ...]:
    if a == 0:
        raise ValueError("a cannot be 0")

    d = get_discriminant(a, b, c)
    if d < 0:
        raise ValueError("No real roots")
    if d == 0:
        return (-b / (2 * a),)

    sqrt_d = math.sqrt(d)
    return ((-b - sqrt_d) / (2 * a), (-b + sqrt_d) / (2 * a))


def extract_biquadratic_roots(t: float) -> tuple[float, ...]:
    if t > 0:
        root = math.sqrt(t)
        return (root, -root)
    if t == 0:
        return (0.0,)
    return ()


def solve(a: float, b: float, c: float) -> tuple[float, ...]:
    t_roots = get_quadratic_roots(a, b, c)

    valid_t = filter(lambda t: t >= 0, t_roots)
    roots_stream = chain.from_iterable(map(extract_biquadratic_roots, valid_t))


    return tuple(sorted(set(roots_stream)))