import sys
from typing import Sequence


def try_parse_float(token: str) -> float | None:
    """Чистая функция: безопасно преобразует строку в float или возвращает None."""
    try:
        return float(token)
    except ValueError:
        return None


def parse_coefficients(tokens: Sequence[str]) -> tuple[float, float, float] | None:
    """Чистая функция: валидирует длину и преобразует набор строк в тройку float через map."""
    if len(tokens) != 3:
        return None
    parsed = tuple(map(try_parse_float, tokens))
    return parsed if all(x is not None for x in parsed) else None  # type: ignore[return-value]


def get_args_from_cli(argv: Sequence[str]) -> tuple[float, float, float] | None:
    """Парсинг аргументов командной строки."""
    return parse_coefficients(argv[1:]) if len(argv) == 4 else None


def get_args_from_console(
    prompt: str = "Enter a, b, c separated by space: ",
) -> tuple[float, float, float]:
    """
    Рекурсивный ввод с консоли (вместо императивного цикла while).
    В функциональной парадигме повторные попытки моделируются рекурсией.
    """
    tokens = input(prompt).strip().split()
    coeffs = parse_coefficients(tokens)

    if coeffs is not None:
        return coeffs

    print("Please enter valid numbers")
    return get_args_from_console(prompt)


def get_input(argv: Sequence[str] | None = None) -> tuple[float, float, float]:
    """
    Основная композиционная функция получения входных данных:
    пытается взять аргументы из CLI, а при их отсутствии/невалидности переходит к рекурсивному вводу.
    """
    args = sys.argv if argv is None else argv
    cli_coeffs = get_args_from_cli(args)
    return cli_coeffs if cli_coeffs is not None else get_args_from_console()


if __name__ == "__main__":
    from solver3 import solve

    a, b, c = get_input()
    print(f"Inputs: a={a}, b={b}, c={c}")
    print("Roots:", solve(a, b, c))
