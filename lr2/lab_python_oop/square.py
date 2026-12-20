from colorama import Fore
from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    FIGURE_TYPE = "Квадрат"

    @classmethod
    def get_figure_type(cls) -> str:
        return cls.FIGURE_TYPE

    def __init__(self, side: float, color: str):
        self.side = side
        super().__init__(width=side, height=side, color=color)

    def __repr__(self) -> str:
        return (f"{self.get_figure_type()}: цвет {self.color.color}, сторона {self.side}, " +
                f"площадь {self.area():.2f}")

    def __str__(self) -> str:
        return f"{self.color.print_color}{repr(self)}{Fore.RESET}"
