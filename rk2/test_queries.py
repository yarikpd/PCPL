import unittest

from rk2.main import (
    Browser, Computer, BrowserComputer, query_v1, query_v2, query_v3,
)


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.computers = [
            Computer(1, 'ПК 1'),
            Computer(2, 'ПК 2'),
            Computer(3, 'ПК без браузеров'),
        ]
        self.browsers = [
            Browser(1, 'Атом', 800, 1),
            Browser(2, 'Chrome', 500, 1),
            Browser(3, 'Аврора', 300, 2),
        ]
        self.links = [
            BrowserComputer(1, 1),
            BrowserComputer(1, 2),
            BrowserComputer(2, 1),
            BrowserComputer(2, 3),
        ]

    def test_v1(self):
        self.assertEqual(
            query_v1(self.computers, self.browsers),
            [('Атом', 'ПК 1'), ('Аврора', 'ПК 2')],
        )
        self.assertEqual(query_v1(self.computers, []), [])

    def test_v2(self):
        self.assertEqual(
            query_v2(self.computers, self.browsers),
            [('ПК 2', 300), ('ПК 1', 500)],
        )
        self.assertEqual(query_v2(self.computers, []), [])

    def test_v3(self):
        self.assertEqual(
            query_v3(self.computers, self.browsers, self.links),
            [
                ('Chrome', 'ПК 1'),
                ('Аврора', 'ПК 2'),
                ('Атом', 'ПК 1'),
                ('Атом', 'ПК 2'),
            ],
        )
        self.assertEqual(query_v3(self.computers, self.browsers, []), [])


if __name__ == '__main__':
    unittest.main()
