import time
from contextlib import contextmanager


class cm_timer_1:
    """
    Контекстный менеджер на основе класса для измерения времени выполнения.
    """
    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start_time
        print(f"time: {elapsed}")


@contextmanager
def cm_timer_2():
    """
    Контекстный менеджер с использованием contextlib для измерения времени выполнения.
    """
    start_time = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start_time
        print(f"time: {elapsed}")


if __name__ == '__main__':
    print("--- Тестирование cm_timer_1 (класс) ---")
    with cm_timer_1():
        time.sleep(1.5)

    print("\n--- Тестирование cm_timer_2 (contextlib) ---")
    with cm_timer_2():
        time.sleep(1.5)
