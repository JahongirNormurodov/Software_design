import math
class Shape:
    def __init__(self , name):
        self.name = name

    def perimeter(self):
        raise NotImplementedError("Perimeter is not implemented")

    def area(self):
        raise NotImplementedError("Area is not implemented")


class Square(Shape):
    def __init__(self , name,side):
        super().__init__(name)
        self.side = side

    def perimeter(self):
        return 4 * self.side

    def area(self):
        return  self.side **2


class Circle(Shape):
    def __init__(self , name, radius):
        super().__init__(name)
        self.radius = radius


    def perimeter(self):
        return 2 * math.pi * self.radius



    def area(self):
        return math.pi * self.radius ** 2

example = [Square("sq",3),Circle("ci",2)] ## shunchaki qavs ichiga oldik []
for obj in example:
    n = obj.name
    a = obj.area()
    p =  obj.perimeter()
    print(f"{n} has perimetr {p:.2f} and area {a:.2f}")