try:
    from lab_python_fp.gen_random import gen_random
except ModuleNotFoundError:
    from gen_random import gen_random


class Unique(object):
    """
    Итератор для удаления дубликатов.
    Принимает массив или генератор, итерируется по элементам, пропуская дубликаты.
    Именованный параметр ignore_case (bool, по умолчанию False) определяет,
    считать ли одинаковыми строки в разном регистре.
    """
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.items = iter(items)
        self.used = set()

    def __next__(self):
        while True:
            item = next(self.items)
            key = item.lower() if self.ignore_case and isinstance(item, str) else item
            if key not in self.used:
                self.used.add(key)
                return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    print("--- Тест 1: список с повторяющимися числами ---")
    data1 = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(list(Unique(data1)))

    print("\n--- Тест 2: генератор случайных чисел ---")
    data2 = gen_random(10, 1, 3)
    print(list(Unique(data2)))

    print("\n--- Тест 3: строки с ignore_case=False ---")
    data3 = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data3)))

    print("\n--- Тест 4: строки с ignore_case=True ---")
    print(list(Unique(data3, ignore_case=True)))
