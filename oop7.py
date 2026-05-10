class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width
    
    def calc_area(self):
        area = self.__length * self.__width
        return area
    
    def display_details(self):
        print("Length :", self.__length)
        print("Width :", self.__width)
        print("Area :", self.calc_area())

Rect1 = Rectangle(12,8)
Rect2 = Rectangle(5.5,3.2)
Rect1.display_details()
Rect2.display_details()
