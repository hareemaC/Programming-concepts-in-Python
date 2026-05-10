class Point:
    def __init__(self):
        self.__xpos = 0
        self.__ypos = 0
    
    def set_xpos(self,x):
        self.__xpos = x
    
    def set_ypos(self,y):
        self.__ypos = y
    
    def get_xpos(self):
        return self.__xpos
    
    def get_ypos(self):
        return self.__ypos

class Shape: #BASE CLASS
    def __init__(self,i):
        self.__id = i
        self.__color = "black"
    
    def change_color(self,c):
        self.__color = c
    
    def get_id(self):
        return self.__id
    
    def get_color(self):
        return self.__color
    
    def print_details(self):
        print("Id: " , self.__id , "color: ",self.__color )
    
class Rectangle(Shape):
    def __init__(self, i, l , w):
        super().__init__(i)
        self.__length = l
        self.__width = w
        self.__rec_point = Point()

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width
    
    def print_details(self):
        super().print_details()
        print("Length: ", self.__length, "Width: ", self.__width)
        print("X position: ", self.__rec_point.get_xpos())
        print("Y position: ", self.__rec_point.get_ypos())
        
    def set_recpoint(self,x,y):
        self.__rec_point.set_xpos(x)
        self.__rec_point.set_ypos(y)

class Circle(Shape):
    def __init__(self, i, r):
        super().__init__(i)
        self.__radius = r

    def get_radius(self):
        return self.__radius
    
    def print_details(self):
        super().print_details()
        print("Radius: ", self.__radius)

#MAIN MODULE
r = Rectangle(3,5.5,6.6)
r.set_recpoint(3,3)
r.print_details()
