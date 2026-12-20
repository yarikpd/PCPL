from colorama import Fore
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.figure_color import FigureColor


class Rectangle(GeometricFigure):
    FIGURE_TYPE = "Прямоугольник"

    @classmethod
    def get_figure_type(cls) -> str:
        return cls.FIGURE_TYPE

    def __init__(self, width: float, height: float, color: str):
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    def area(self) -> float:
        return self.width * self.height

    def __repr__(self) -> str:
        return (f"{self.get_figure_type()}: цвет {self.color.color}, ширина {self.width}, " +
                f"высота {self.height}, площадь {self.area():.2f}")

    def __str__(self) -> str:
        return f"{self.color.print_color}{repr(self)}{Fore.RESET}"
