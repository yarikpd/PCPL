import math
import unittest
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.figure_color import FigureColor
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class TestLabPythonOOP(unittest.TestCase):
    def test_abstract_figure(self):
        """Проверка невозможности создания экземпляра абстрактного класса."""
        with self.assertRaises(TypeError):
            # pyrefly: ignore [bad-instantiation]
            GeometricFigure()

    def test_figure_color(self):
        """Проверка работы геттера и сеттера класса FigureColor."""
        color = FigureColor("синий")
        self.assertEqual(color.color, "синий")
        color.color = "красный"
        self.assertEqual(color.color, "красный")

    def test_rectangle(self):
        """Проверка вычисления площади, названия и строкового представления прямоугольника."""
        rect = Rectangle(18, 18, "синий")
        self.assertEqual(Rectangle.get_figure_type(), "Прямоугольник")
        self.assertEqual(rect.get_figure_type(), "Прямоугольник")
        self.assertEqual(rect.color.color, "синий")
        self.assertEqual(rect.area(), 324.0)
        self.assertIn("Прямоугольник", repr(rect))
        self.assertIn("синий", repr(rect))
        self.assertIn("324.00", repr(rect))

    def test_circle(self):
        """Проверка вычисления площади, названия и строкового представления круга."""
        circle = Circle(18, "зеленый")
        self.assertEqual(Circle.get_figure_type(), "Круг")
        self.assertEqual(circle.get_figure_type(), "Круг")
        self.assertEqual(circle.color.color, "зеленый")
        expected_area = math.pi * (18 ** 2)
        self.assertAlmostEqual(circle.area(), expected_area, places=5)
        self.assertIn("Круг", repr(circle))
        self.assertIn("зеленый", repr(circle))
        self.assertIn("{:.2f}".format(expected_area), repr(circle))

    def test_square(self):
        """Проверка квадрата: наследование от Rectangle, площадь, строковое представление."""
        square = Square(18, "красный")
        self.assertIsInstance(square, Rectangle)
        self.assertIsInstance(square, GeometricFigure)
        self.assertEqual(Square.get_figure_type(), "Круг" if False else "Квадрат")
        self.assertEqual(square.get_figure_type(), "Квадрат")
        self.assertEqual(square.color.color, "красный")
        self.assertEqual(square.side, 18)
        self.assertEqual(square.area(), 324.0)
        self.assertIn("Квадрат", repr(square))
        self.assertIn("красный", repr(square))
        self.assertIn("324.00", repr(square))


if __name__ == "__main__":
    unittest.main()
