import sys
import random

from solver1 import solve as s1
from solver2 import Solver as S2
from solver3 import solve as s3

def is_float(a: str):
    for i in a:
        if i not in "0123456789.-":
            return False
    return True

def get_args() -> tuple[float, float, float]:
    args = sys.argv
    
    if len(args) != 4:
        raise ValueError("Please provide 3 arguments")

    try:
        a = float(args[1])
        b = float(args[2])
        c = float(args[3])
    except ValueError:
        raise ValueError("Arguments must be floats")

    return a, b, c

def get_args_from_console() -> tuple[float, float, float]:
    a, b, c = map(str, input("Enter a, b, c separated by space: ").split())

    while not is_float(a) or not is_float(b) or not is_float(c):
        print("Please enter valid numbers")
        a, b, c = map(str, input("Enter a, b, c separated by space: ").split())
    
    return float(a), float(b), float(c)
    

def main():
    try:
        a, b, c = get_args()
    except ValueError:
        a, b, c = get_args_from_console()

    res = s1(a, b, c)
    s2_inst = S2(a, b, c)
    res2 = s2_inst.solve()
    res3 = s3(a, b, c)
    print("with funcs:", res)
    print("with class:", res2)
    print("with paradigm:", res3)
    print("random number (1-100):", random.randint(1, 100))

if __name__ == "__main__":
    main()