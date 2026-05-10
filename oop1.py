class item:
    def __init__(self):
        self.__itemid = 0
        self.__name = ""
        self.__price = 0.0
    
    def set_id(self,id):
        self.__itemid = id
    
    def set_name(self,name):
        self.__name = name
    
    def set_price(self,price):
        self.__price = price

    def get_id(self):
        return self.__itemid
    
    def get_name(self):
        return self.__name
    
    def get_price(self):
        return self.__price

# *******MAIN MODULE*******

t1 = item()
t2 = item()
t1.set_id(34)
t1.set_name("mouse")
t1.set_price(4500.45)
t2.set_id(67)
t2.set_name("dvd")
t2.set_price(500.35)
print(t1.get_id())
print(t1.get_name())
print(t1.get_price())
print(t2.get_id())
print(t2.get_name())
print(t2.get_price())
