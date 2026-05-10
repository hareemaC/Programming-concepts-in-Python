
class employee:
    def __init__(self):
        self.__name = ""
        self.__id = 0
        self.__position = ""
        self.__building = 0
    
    def set_name(self,n):
        self.__name = n
    
    def set_id(self,id):
        self.__id = id
    
    def set_position(self,p):
        self.__position = p
    
    def set_building(self,b):
        self.__building = b

    def get_name(self):
        return self.__name
    
    def get_id(self):
        return self.__id
    
    def get_position(self):
        return self.__position
    
    def get_building(self):
        return self.__building



employee1 = employee()
employee1.set_name("hafsa")
employee1.set_id(404)
employee1.set_position("accountant")
employee1.set_building(5)
print(employee1.get_name())
print(employee1.get_id())
print(employee1.get_position())
print(employee1.get_building())