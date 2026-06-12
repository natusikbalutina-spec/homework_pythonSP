import math


def square(side):
    area = side * side
    if not isinstance(side, int):
        return math.ceil(area)
    return area


num_side = int(input("Введите сторону квадрата: "))
print(square(num_side))
