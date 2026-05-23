class Shape:
    def area(self):
        print("Area of shape")

class Rectangle(Shape):
    def __init__(self, l, b):
        self.__length = l
        self.__breadth = b

    def area(self):
        print("Area of Rectangle =", self.__length * self.__breadth)

class Square(Shape):
    def __init__(self, s):
        self.__side = s

    def area(self):
        print("Area of Square =", self.__side * self.__side)

r = Rectangle(5, 4)
s = Square(6)

r.area()
s.area()