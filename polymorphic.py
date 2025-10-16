
class Shape:
    def area(self):
        pass

class Circle(Shape):
    def _init_(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def _init_(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

def print_areas(shapes):
    for shape in shapes:
        print(shape.area())

#Example usage
shapes = [Circle(3), Rectangle(4, 5)]
print_areas(shapes)
