from colorama import init
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    init(autoreset=True)
    variant = 18

    rectangle = Rectangle(variant, variant, "blue")
    circle = Circle(variant, "green")
    square = Square(variant, "red")

    print(rectangle)
    print(circle)
    print(square)


if __name__ == "__main__":
    main()
