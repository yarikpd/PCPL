from colorama import Fore
import math
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.figure_color import FigureColor


class Circle(GeometricFigure):
    FIGURE_TYPE = "Круг"

    @classmethod
    def get_figure_type(cls) -> str:
        return cls.FIGURE_TYPE

    def __init__(self, radius: float, color: str):
        self.radius = radius
        self.color = FigureColor(color)

    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    def __repr__(self) -> str:
        return (f"{self.get_figure_type()}: цвет {self.color.color}, радиус {self.radius}, " +
                f"площадь {self.area():.2f}")

    def __str__(self) -> str:
        return f"{self.color.print_color}{repr(self)}{Fore.RESET}"
