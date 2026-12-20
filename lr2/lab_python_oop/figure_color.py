from colorama import Fore
class FigureColor:
    """Класс «Цвет фигуры» с дескриптором свойства для описания цвета."""

    def __init__(self, color: str = None):
        self._color = color
        
        self.print_color = ""
        for key in vars(Fore):
            if key.lower() == color:
                self.print_color = vars(Fore)[key]
                break

    @property
    def color(self) -> str:
        """Свойство (getter) для получения цвета фигуры."""
        return self._color

    @color.setter
    def color(self, value: str):
        """Свойство (setter) для установки цвета фигуры."""
        self._color = value
