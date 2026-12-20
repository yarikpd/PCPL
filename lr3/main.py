import os
import sys

# Добавляем директорию lr3 в sys.path для корректных импортов
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lab_python_fp.cm_timer import cm_timer_1
from lab_python_fp.process_data import f1, f2, f3, f4, data


def main():
    with cm_timer_1():
        f4(f3(f2(f1(data))))


if __name__ == '__main__':
    main()
