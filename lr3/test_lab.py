import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.unique import Unique
from lab_python_fp.sort import data as sort_data
from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1, cm_timer_2
from lab_python_fp.process_data import f1, f2, f3, f4


class TestLabPythonFP(unittest.TestCase):

    def test_field_single_arg(self):
        goods = [
            {'title': 'Ковер', 'price': 2000, 'color': 'green'},
            {'title': 'Диван для отдыха', 'color': 'black'},
            {'title': None, 'color': 'white'}
        ]
        result = list(field(goods, 'title'))
        self.assertEqual(result, ['Ковер', 'Диван для отдыха'])

    def test_field_multiple_args(self):
        goods = [
            {'title': 'Ковер', 'price': 2000, 'color': 'green'},
            {'title': 'Диван для отдыха', 'color': 'black'},
            {'title': None, 'price': None}
        ]
        result = list(field(goods, 'title', 'price'))
        self.assertEqual(result, [
            {'title': 'Ковер', 'price': 2000},
            {'title': 'Диван для отдыха'}
        ])

    def test_gen_random(self):
        res = list(gen_random(10, 1, 5))
        self.assertEqual(len(res), 10)
        for num in res:
            self.assertTrue(1 <= num <= 5)

    def test_unique_numbers(self):
        data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
        self.assertEqual(list(Unique(data)), [1, 2])

    def test_unique_generator(self):
        data = gen_random(20, 1, 3)
        res = list(Unique(data))
        self.assertTrue(set(res).issubset({1, 2, 3}))
        self.assertEqual(len(res), len(set(res)))

    def test_unique_ignore_case_false(self):
        data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
        self.assertEqual(list(Unique(data)), ['a', 'A', 'b', 'B'])

    def test_unique_ignore_case_true(self):
        data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
        self.assertEqual(list(Unique(data, ignore_case=True)), ['a', 'b'])

    def test_sort(self):
        sorted_no_lambda = sorted(sort_data, key=abs, reverse=True)
        sorted_with_lambda = sorted(sort_data, key=lambda x: abs(x), reverse=True)
        self.assertEqual(sorted_no_lambda, sorted_with_lambda)
        # Verify descending order of absolute values
        for i in range(len(sorted_no_lambda) - 1):
            self.assertGreaterEqual(abs(sorted_no_lambda[i]), abs(sorted_no_lambda[i + 1]))

    def test_print_result_decorator(self):
        @print_result
        def dummy_scalar():
            return 42

        @print_result
        def dummy_list():
            return [1, 2]

        @print_result
        def dummy_dict():
            return {'a': 1, 'b': 2}

        self.assertEqual(dummy_scalar(), 42)
        self.assertEqual(dummy_list(), [1, 2])
        self.assertEqual(dummy_dict(), {'a': 1, 'b': 2})

    def test_cm_timers(self):
        with cm_timer_1():
            pass

        with cm_timer_2():
            pass

    def test_process_data_pipeline(self):
        mock_data = [
            {'job-name': 'Программист Python'},
            {'job-name': 'программист python'},
            {'job-name': 'Программист C#'},
            {'job-name': 'Дизайнер'}
        ]
        res1 = f1(mock_data)
        self.assertEqual(len(res1), 3)  # Программист Python, Программист C#, Дизайнер
        res2 = f2(res1)
        self.assertEqual(len(res2), 2)  # Программист Python, Программист C#
        self.assertTrue(all(p.lower().startswith('программист') for p in res2))
        res3 = f3(res2)
        self.assertEqual(len(res3), 2)
        self.assertTrue(all(p.endswith('с опытом Python') for p in res3))
        res4 = f4(res3)
        self.assertEqual(len(res4), 2)
        self.assertTrue(all('зарплата' in p and 'руб.' in p for p in res4))


if __name__ == '__main__':
    unittest.main()
