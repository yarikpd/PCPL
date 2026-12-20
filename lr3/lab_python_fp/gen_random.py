import random


def gen_random(num_count, begin, end):
    """
    Генератор gen_random последовательно выдает заданное количество
    случайных чисел в диапазоне от begin до end включительно.
    """
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == '__main__':
    print("gen_random(5, 1, 3):")
    result = list(gen_random(5, 1, 3))
    print(', '.join(map(str, result)))
